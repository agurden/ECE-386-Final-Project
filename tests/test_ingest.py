"""Offline checks; fixture text is synthetic, not Duke policy."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, implementation step 1.
import json
from pathlib import Path
import tempfile
import unittest

from src.ingest import build_chunks, chunk_text, fit_token_budget


class IngestionTests(unittest.TestCase):
    def test_token_fitting_preserves_long_text_and_metadata(self):
        class CharacterTokenizer:
            def num_special_tokens_to_add(self, pair=False):
                return 2

            def encode(self, text, **kwargs):
                return [0] + list(text) + [1]

            def __call__(self, text, **kwargs):
                return {"offset_mapping": [(i, i + 1) for i in range(len(text))]}

        tokenizer = CharacterTokenizer()
        source = {"chunk_id": "fixture:0000", "text": "abcdefghijklmnop", "pdf_page": 12}
        parts = fit_token_budget([source], tokenizer, max_tokens=10, overlap_tokens=2)
        self.assertGreater(len(parts), 1)
        self.assertTrue(all(len(tokenizer.encode(p['text'])) <= 10 for p in parts))
        self.assertTrue(all(p['pdf_page'] == 12 for p in parts))
        self.assertTrue(source['text'].startswith(parts[0]['text']))
        self.assertTrue(source['text'].endswith(parts[-1]['text']))
        self.assertEqual(set(''.join(p['text'] for p in parts)), set(source['text']))

    def test_overlap_preserves_tail_without_extra_chunk(self):
        self.assertEqual(chunk_text("a b c d e f g", 4, 1), ["a b c d", "d e f g"])
        self.assertEqual(chunk_text("  a\n b  ", 4, 1), ["a b"])
        self.assertEqual(chunk_text("", 4, 1), [])
        with self.assertRaises(ValueError):
            chunk_text("a", 4, 4)

    def test_metadata_and_source_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "fixture.txt").write_text("Synthetic example text only.", encoding="utf-8")
            source = dict(source_id="fixture", title="Synthetic fixture", url="https://example.duke.edu/fixture",
                          accessed_at="2026-11-27", file="fixture.txt", academic_year="2026-2027",
                          pdf_url="https://example.duke.edu/bulletin.pdf", pdf_page=45)
            manifest = root / "sources.json"

            def save():
                manifest.write_text(json.dumps([source]), encoding="utf-8")

            save()
            chunks = build_chunks(manifest, root)
            self.assertEqual(chunks[0]["url"], source["url"])
            self.assertEqual(chunks[0]["chunk_id"], "fixture:0000")
            self.assertEqual(chunks[0]["pdf_page"], 45)
            self.assertEqual(chunks[0]["pdf_url"], source["pdf_url"])
            self.assertEqual(chunks[0]["academic_year"], "2026-2027")
            for bad_url in ("https://duke.edu.evil.example/", "http://duke.edu/"):
                source["url"] = bad_url
                save()
                with self.assertRaises(ValueError):
                    build_chunks(manifest, root)
            source["url"] = "https://example.duke.edu/fixture"
            source["file"] = "../outside.txt"
            save()
            with self.assertRaises(ValueError):
                build_chunks(manifest, root)


if __name__ == "__main__":
    unittest.main()
