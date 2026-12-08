"""Checks for entry-cohort boundaries; unknown metadata is not an applicability claim."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, program guide discovery step.
import unittest
from src.scope import cohort_allows, entry_term, verified_ece_handbook_sources


class CohortScopeTests(unittest.TestCase):
    def test_entry_term_is_not_an_earlier_mentioned_offering_term(self):
        question = 'For Spring 2027 courses, I started Duke in Fall 2024. Which handbook?'
        self.assertEqual(entry_term(question), entry_term('I entered in Fall 2024'))
        self.assertEqual(entry_term('Which handbook applies to Fall 2024 entrants?'), entry_term('I entered in Fall 2024'))

    def test_handbook_lookup_uses_verified_cohort_covers_not_mixed_html(self):
        early = {'source_id':'early', 'collector':'ece-departmental-v1', 'title':'ECE Handbook earlier entrants',
                 'pdf_page':1, 'cohort':'Students matriculating Summer 2025 or before'}
        late = {**early, 'source_id':'late', 'cohort':'Students matriculating Fall 2025 or later'}
        mixed = {'title':'ECE planning page with both handbooks', 'collector':'resource-html-v1'}
        self.assertEqual(verified_ece_handbook_sources('I entered Duke in Spring 2024. Which ECE handbook applies?',
                                                     [early,late,mixed]), [early])
        self.assertEqual(verified_ece_handbook_sources('Which ECE handbook should I use?', [early,late]), [])
        self.assertIsNone(verified_ece_handbook_sources('What is ECE 230L about?', [early,late]))

    def test_explicit_entry_term_filters_incompatible_handbooks(self):
        earlier = entry_term('I started Duke in Fall 2024. Which handbook?')
        later = entry_term('I matriculated in Fall 2026. Which handbook?')
        self.assertFalse(cohort_allows('Students matriculating Fall 2025 or later', earlier))
        self.assertTrue(cohort_allows('Students matriculating Summer 2025 or before', earlier))
        self.assertTrue(cohort_allows('Students matriculating Fall 2025 or later', later))
        self.assertFalse(cohort_allows('Students matriculating Summer 2025 or before', later))

    def test_offering_term_is_not_entry_term_and_unknown_metadata_is_not_filtered(self):
        self.assertIsNone(entry_term('Which classes are offered in Fall 2026?'))
        self.assertTrue(cohort_allows('Not verified', entry_term('I started in Fall 2024')))


if __name__ == '__main__':
    unittest.main()
