"""Protect source qualifications and distinguish rendering from model generation."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, deterministic rule rendering.
import unittest
from unittest.mock import patch
from src.answer import answer_question
from src.render_rules import render


def base(kind, **fields):
    return {'structured_kind':kind, 'source_id':'fixture', 'chunk_id':'fixture:0',
            'title':'Synthetic source', 'url':'https://example.duke.edu',
            'accessed_at':'2026-11-28', 'academic_year':'2026-2027', 'text':'Fixture', **fields}


class RuleRenderingTests(unittest.TestCase):
    def test_partial_guidance_scope_and_missing_field_caveat_are_mandatory(self):
        passages = [base('minor_guidance', target_course='ECE100L', guidance={
                    'scope':'Example minor planning', 'prerequisite':'ECE 50'}),
                    base('catalog_field_absence', target_course='ECE100L')]
        result = render(passages)
        self.assertTrue(result['answer'].startswith('Partial answer'))
        self.assertIn('Example minor planning ONLY', result['answer'])
        self.assertIn('does not establish the complete', result['answer'])
        self.assertIn('This does not mean there are no prerequisites', result['answer'])
        self.assertIn('ECE 50', result['answer'])
        self.assertEqual(result['answer_completeness'], 'partial')
        self.assertIsNone(result['model'])

    def test_course_label_and_grouped_expression_are_copied_without_reversal(self):
        expression = '(EGR 100 OR COMPSCI 101) AND (MATH 10 OR equivalent)'
        result = render([base('course_rule', target_course='ECE100L',
                            rule={'label':'Prerequisite/corequisite', 'expression':expression})])
        self.assertIn('Prerequisite/corequisite: ' + expression, result['answer'])
        self.assertEqual(result['sources'][0]['citation'], 1)

    def test_program_preserves_qualifiers_and_paired_alternatives(self):
        leaf = lambda text: {'text':text, 'children':[]}
        node = {'text':'Required Courses', 'children':[
            {'text':'CS 200, or two of the following courses:', 'children':[
                leaf('one of MATH 101 or 102'), leaf('one of MATH 201 or 202')]},
            leaf('Three electives with QC code; at most one independent study; DUS approval required.')]}
        item = base('program_section', program_name='Fixture BS', section_node=node,
                    section_mode='ALL', program_totals=[{'text':'15 major units. 34 degree units.'}])
        result = render([item])
        self.assertIn('15 major units. 34 degree units.', result['answer'])
        self.assertIn('EITHER CS 200 OR BOTH groups below', result['answer'])
        for condition in ['one of MATH 101 or 102', 'one of MATH 201 or 202',
                          'QC code', 'at most one independent study', 'DUS approval required']:
            self.assertIn(condition, result['answer'])
        self.assertIn('not a personal degree audit', result['answer'])

    def test_absent_field_alone_cannot_become_no_prerequisites(self):
        result = render([base('catalog_field_absence', target_course='ECE100L')])
        self.assertEqual(result['status'], 'insufficient_evidence')
        self.assertEqual(result['answer_completeness'], 'partial')

    def test_source_difference_is_shown_with_both_citations_without_merging(self):
        section = base('program_section', program_name='Fixture BS',
                       section_node={'text':'AI Courses','children':[{'text':'CS 100','children':[]}]},
                       section_mode='ALL', program_totals=[])
        conflict = base('source_conflict', program_name='Fixture BS', conflict={
                        'section_prefix':'AI Courses', 'message':'Department list differs; this card follows the bulletin.'})
        result = render([section, conflict])
        self.assertIn('Source difference:', result['answer'])
        self.assertIn('[1, 2]', result['answer'])
        self.assertEqual(result['answer_completeness'], 'source_record_with_conflict')

    def test_unknown_record_or_operator_and_mixed_years_fail_closed(self):
        with self.assertRaises(ValueError):
            render([base('unknown')])
        p = base('program_section', program_name='Fixture BS', section_node={'text':'Courses','children':[]},
                 section_mode='MAYBE', program_totals=[])
        with self.assertRaises(ValueError):
            render([p])
        p['section_mode'] = 'ALL'
        with self.assertRaises(ValueError):
            render([p, {**p, 'academic_year':'2025-2026'}])

    def test_app_rendering_skips_both_embedding_search_and_generator(self):
        passages = [base('course_rule', target_course='ECE100L', rule={'label':'Prerequisite','expression':'ECE50'})]
        with patch('src.answer.retrieve_structured', return_value=passages), \
             patch('src.answer.search') as search, patch('src.answer.generate') as model:
            result = answer_question('What prerequisites does ECE100L have?',
                                     {'model':'fixture', 'structured_pilot':True, 'structured_output':'render'})
        search.assert_not_called()
        model.assert_not_called()
        self.assertEqual(result['answer_mode'], 'structured_source_rendering')
        self.assertEqual(result['generation_seconds'], 0)

    def test_out_of_scope_support_question_still_uses_rag(self):
        passages = [{'chunk_id':'fixture', 'text':'Supported service'}]
        with patch('src.answer.retrieve_structured', return_value=None), \
             patch('src.answer.search', return_value=passages) as search, \
             patch('src.answer.generate', return_value={'status':'answered'}) as model:
            result = answer_question('Where can I get presentation help?', {'model':'fixture','structured_pilot':True})
        search.assert_called_once()
        model.assert_called_once()
        self.assertEqual(result['evidence_pipeline'], 'embedding_retrieval')
