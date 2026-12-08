"""Source-layout integrity checks; these do not grade model answer quality."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, ECE overview and active-server fix.
from pathlib import Path
import re
import tempfile
import unittest

from src.context_layout import normalized, restore_context_layout, restore_html_section, select_overview_context

HTML = '''<button aria-controls="requirements"><h3>Degree Requirements</h3></button>
<div id="requirements"><p>Ten courses are required.</p><ul>
<li>General courses</li><li>Major courses<ul><li>Three foundations</li>
<li>Two electives<ul><li>Option A</li><li>Option B</li></ul></li>
<li>One design course</li></ul></li></ul><p>Count each course once.</p></div>'''
PASSAGE = {'source_id':'plan','chunk_id':'plan:0','context_section':'Degree Requirements',
           'text':'Degree Requirements Ten courses are required. General courses Major courses '
                  'Three foundations Two electives Option A Option B One design course Count each course once.'}


class ContextLayoutTests(unittest.TestCase):
    def test_broad_overview_selects_complete_degree_page_without_inventing_content(self):
        program = {'catalog_kind':'program','catalog_heading':'Astronomy (BSE)','text':'Major-only list'}
        passages = [program, PASSAGE]
        selected = select_overview_context('How are graduation requirements broken down for an astronomy major?', passages)
        self.assertEqual(selected, [PASSAGE])
        self.assertIs(selected[0], PASSAGE)
        incomplete = [{**PASSAGE, 'context_incomplete':True}, program]
        self.assertIs(select_overview_context('Astronomy degree requirements overview?', incomplete), incomplete)

    def test_specific_courses_cohorts_and_comparisons_keep_all_context(self):
        passages = [PASSAGE, {'text':'Other useful evidence'}]
        for question in ('What does ORBIT 230L require for the major?',
                         'I entered Fall 2026. Degree requirement breakdown?',
                         'Compare both degree requirement overviews.',
                         'How do I sign up for tutoring?'):
            with self.subTest(question=question):
                self.assertIs(select_overview_context(question, passages), passages)

    def test_restores_list_depth_without_changing_words_or_provenance(self):
        restored = restore_html_section(PASSAGE, HTML)
        self.assertEqual(restored['context_layout'], 'verified_html_lists')
        self.assertIn('  - Two electives\n    - Option A\n    - Option B\n  - One design course', restored['text'])
        self.assertEqual(normalized(re.sub(r'^\s*- ', '', restored['text'], flags=re.M)), PASSAGE['text'])
        self.assertEqual(restored['chunk_id'], 'plan:0')
        self.assertNotIn('context_layout', PASSAGE)

    def test_changed_source_or_unsupported_structure_leaves_indexed_evidence_unchanged(self):
        self.assertIs(restore_html_section(PASSAGE, HTML.replace('Ten courses', 'Eleven courses')), PASSAGE)
        self.assertIs(restore_html_section(PASSAGE, HTML.replace('aria-controls', 'data-target')), PASSAGE)

    def test_local_sidecar_lookup_and_missing_sidecar_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'planning.html').write_text(HTML, encoding='utf-8')
            inventory = [{'source_id':'plan','file':'planning.txt'}]
            restored = restore_context_layout([PASSAGE], inventory, root)
            self.assertEqual(restored[0]['context_layout'], 'verified_html_lists')
            self.assertEqual(restore_context_layout([PASSAGE], [], root), [PASSAGE])
            self.assertEqual(restore_context_layout([PASSAGE], [{'source_id':'plan','file':'missing.txt'}], root), [PASSAGE])

    def test_sidecar_cannot_escape_raw_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = root/'raw'
            raw.mkdir()
            (root/'outside.html').write_text(HTML, encoding='utf-8')
            inventory = [{'source_id':'plan','file':'../outside.txt'}]
            self.assertEqual(restore_context_layout([PASSAGE], inventory, raw), [PASSAGE])


if __name__ == '__main__':
    unittest.main()
