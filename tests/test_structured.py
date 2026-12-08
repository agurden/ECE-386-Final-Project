"""Check structure, direction, scope and stale-data rejection without model calls."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, structured evidence pilot.
import json
from pathlib import Path
import tempfile
import unittest
from src.structured import outline, prerequisite_field, render_node, retrieve, sha, node_sources, course_list_difference


class StructuredTests(unittest.TestCase):
    def test_explicit_course_difference_is_not_silently_merged(self):
        self.assertTrue(course_list_difference('COMPSCI 100 or 200', 'COMPSCI 101 or 200'))
        self.assertFalse(course_list_difference('COMPSCI100', 'COMPSCI 100'))
    def test_multilevel_alternative_survives_continuation_and_stops_at_optional(self):
        docs = [('p1', 'Academic Requirements\nAt least 5 units.\n• Required Courses (2 units)\n◦ CS 200, or two of the following courses:\n▪ one of MATH 101 or 102\n'),
                ('p2', '2026-27 Undergraduate Bulletin: Fixture\n▪ one of MATH 201 or 202\n◦ CS 300\nAreas of Concentration\nWrong optional content')]
        tree, totals = outline(docs)
        rendered = '\n'.join(render_node(tree[0], mode='ALL'))
        self.assertIn('EITHER CS 200 OR BOTH:', rendered)
        self.assertIn('(one of MATH 101 or 102) AND (one of MATH 201 or 202)', rendered)
        self.assertNotIn('Wrong optional', rendered)
        self.assertEqual(tree[0]['children'][0]['children'][1]['spans'][0]['source_id'], 'p2')
        self.assertEqual(totals[0]['text'], 'At least 5 units.')

    def test_missing_parent_and_incomplete_choice_fail_instead_of_guessing(self):
        with self.assertRaises(ValueError):
            outline([('p', 'Academic Requirements\n▪ orphan')])
        with self.assertRaises(ValueError):
            render_node({'text':'CS 200, or two of the following courses:', 'children':[]})

    def test_field_preserves_corequisite_and_and_or(self):
        rule = prerequisite_field('Target: ECE100L\nPrerequisite/corequisite: (Engineering 101 or 102) and (Math 20 or equivalent).')
        self.assertEqual(rule['label'], 'Prerequisite/corequisite')
        self.assertEqual(rule['expression'], '(Engineering 101 or 102) and (Math 20 or equivalent)')
        self.assertIsNone(prerequisite_field('ECE100L has no labeled field.'))

    def test_unrelated_or_historical_question_does_not_route(self):
        for q in ['What are the mathematics minor requirements?', 'What are the computer science minor requirements?',
                  'What are the computer science BS requirements in 2025-26?',
                  'What are the computer science BS requirements in 2026-28?',
                  'What are the computer science BS requirements in Fall 2026?',
                  'I entered Duke in Fall 2020. What are ECE230L prerequisites?',
                  'Is ECE230L a prerequisite for ECE331L?']:
            self.assertIsNone(retrieve(q, Path('nonexistent-fixture-root')))

    def test_source_parts_are_ordered_and_unique(self):
        node = {'spans':[{'source_id':'a'},{'source_id':'a'}], 'children':[
            {'spans':[{'source_id':'b'}], 'children':[]}]}
        self.assertEqual(node_sources(node), ['a','b'])

    def test_unlisted_course_falls_back_without_requiring_built_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            (root / 'data/structured_pilot_seeds.json').write_text('{"courses":{"ECE100L":"s"}}', encoding='utf-8')
            self.assertIsNone(retrieve('What prerequisites does ECE999L have?', root))

    def test_target_direction_and_stale_hash_check(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data/raw').mkdir(parents=True)
            (root / 'data/structured').mkdir()
            seeds = root / 'data/structured_pilot_seeds.json'
            seeds.write_text('{"courses":{"ECE100L":"s"}}', encoding='utf-8')
            raw = root / 'data/raw/course.txt'
            raw.write_text('Course100 requires Course50.', encoding='utf-8')
            data = {'seeds_sha256':sha(seeds), 'sources': {'s': {'source_id':'s', 'file':'course.txt',
                    'text_sha256':sha(raw), 'title':'Fixture', 'url':'https://example.duke.edu', 'accessed_at':'2026-11-28'}},
                    'courses': {'ECE100L': {'source_id':'s', 'explicit': {'label':'Prerequisite',
                     'expression':'ECE50', 'source_quote':'Prerequisite: ECE50.'}}}}
            (root / 'data/structured/pilot.json').write_text(json.dumps(data), encoding='utf-8')
            result = retrieve('What prerequisites does ECE100L have?', root)
            self.assertIn('Target course: ECE100L', result[0]['text'])
            self.assertIn('ECE50', result[0]['text'])
            self.assertIn('Required before target course:', result[0]['text'])
            self.assertNotIn('before or alongside', result[0]['text'])
            raw.write_text('Changed source', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'source changed'):
                retrieve('What prerequisites does ECE100L have?', root)
