"""Synthetic PDF tests for catalog entity boundaries and visual reading order."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, full catalog expansion step.
import unittest
import pymupdf
from src.collect_catalog import split_page


class CatalogExtractionTests(unittest.TestCase):
    def test_out_of_order_pdf_objects_do_not_mix_course_descriptions(self):
        with pymupdf.open() as document:
            page = document.new_page()
            # Insert headings before bodies, reproducing this bulletin's object order.
            page.insert_text((40, 70), 'ABC101 - First Course', fontsize=14.3)
            page.insert_text((40, 270), 'ABC102 - Second Course', fontsize=14.3)
            page.insert_text((40, 100), 'First course evidence.', fontsize=10)
            page.insert_text((40, 300), 'Second course evidence.', fontsize=10)
            segments, _ = split_page(page, {'title':'Previous', 'kind':'course'})
            self.assertEqual(len(segments), 2)
            self.assertIn('First course evidence', segments[0][2])
            self.assertNotIn('Second course evidence', segments[0][2])
            self.assertIn('ABC102', segments[1][0])

    def test_continuation_keeps_previous_program_until_next_heading(self):
        with pymupdf.open() as document:
            page = document.new_page()
            page.insert_text((40, 70), 'Continued requirements for previous program.', fontsize=10)
            page.insert_text((40, 150), 'Example Minor', fontsize=16.8)
            page.insert_text((40, 180), 'New minor requirements.', fontsize=10)
            segments, _ = split_page(page, {'title':'Previous Major', 'kind':'program'})
            self.assertEqual(segments[0][0], 'Previous Major')
            self.assertEqual(segments[1][0], 'Example Minor')


if __name__ == '__main__':
    unittest.main()
