"""Synthetic checks for section boundaries and cross-page policy continuation."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, bulletin expansion step.
import unittest
from src.collect_bulletin import extract_pages


class BulletinExtractionTests(unittest.TestCase):
    def test_skips_outline_and_neighboring_section(self):
        pages = [(10, "A.3. Prior section\nExcluded\nA.4. University Policies\nIn this section:\n"
                  "* A.4.a. Topic\nA.4.a. Topic\nPolicy body\nA.5. University Resources\n"
                  "A.5.a. Resources\nResource body\n10")]
        self.assertEqual(extract_pages(pages), [("A.4", 10, "A.4.a. Topic\nPolicy body"),
                                               ("A.5", 10, "A.5.a. Resources\nResource body")])

    def test_preserves_continuation_numbers_and_stops_at_unselected_section(self):
        pages = [(13, "A.5.c. Support\nFirst paragraph\nDuke University\n13 / 3546"),
                 (14, "Continued qualification\n2\nA.6. Other topic\nExcluded\n14")]
        self.assertEqual(extract_pages(pages)[1], ("A.5", 14, "Continued qualification\n2"))


if __name__ == "__main__":
    unittest.main()
