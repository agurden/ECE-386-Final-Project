"""Offline discovery boundary checks; no websites are contacted."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, program guide discovery step.
import unittest
import json
from pathlib import Path
import tempfile
from src.collect_program_guides import allowed, GRADUATE, reconcile_sources


class ProgramGuideDiscoveryTests(unittest.TestCase):
    def test_repeated_curation_preserves_original_source_and_exclusion_counts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            (root / 'docs').mkdir()
            original = {'source_id':'original', 'url':'https://example.duke.edu/guide', 'collector':'verified'}
            duplicate = {**original, 'source_id':'duplicate', 'collector':'program-guides-v1'}
            manifest = root / 'data/sources.json'
            manifest.write_text(json.dumps([original, duplicate]), encoding='utf-8')
            report = root / 'docs/program_guide_discovery.json'
            report.write_text(json.dumps({'records':[{'url':original['url'], 'source_ids':['duplicate']}]}), encoding='utf-8')
            reconcile_sources(root)
            reconcile_sources(root)
            self.assertEqual(json.loads(manifest.read_text(encoding='utf-8')), [original])
            saved = json.loads(report.read_text(encoding='utf-8'))
            self.assertEqual(saved['records'][0]['source_ids'], ['original'])
            self.assertEqual(saved['curation_exclusions_by_record']['already_collected_elsewhere'], 1)

    def test_official_origin_boundaries(self):
        self.assertTrue(allowed('https://ece.duke.edu/undergraduate/'))
        self.assertTrue(allowed('https://duke.box.com/v/example'))
        self.assertFalse(allowed('https://duke.edu.example.org/'))
        self.assertFalse(allowed('https://www.pratt.edu/'))
        self.assertFalse(allowed('http://math.duke.edu/'))

    def test_graduate_filter_does_not_exclude_undergraduate(self):
        self.assertIsNone(GRADUATE.search('Undergraduate Handbook'))
        self.assertIsNotNone(GRADUATE.search('Graduate Handbook'))


if __name__ == '__main__':
    unittest.main()
