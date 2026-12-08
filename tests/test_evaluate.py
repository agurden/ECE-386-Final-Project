"""Evaluation must preserve failures and leave subjective scores blank."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, evaluation setup.
import csv
import json
from pathlib import Path
import tempfile
import unittest
from src.evaluate import load_cases, run_cases


class EvaluationTests(unittest.TestCase):
    def test_split_counts_and_unreviewed_references(self):
        path = Path('evaluation/questions.json')
        self.assertEqual(len(load_cases(path, 'development')), 20)
        reserved = load_cases(path, 'reserved')
        self.assertEqual(len(reserved), 5)
        self.assertTrue(all(c['reference_status'] == 'draft_needs_student_review' for c in reserved))

    def test_error_does_not_stop_run_or_become_a_score(self):
        cases = [{'id': str(i), 'question': str(i), 'category': 'test',
                  'expected_behavior': 'answer', 'reference_status': 'draft'} for i in range(2)]
        def answer(question, config, top_k):
            if question == '0':
                raise RuntimeError('fixture failure')
            return {'status': 'answered', 'retrieved_passages': [{'text': 'evidence'}]}
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / 'answers.json'
            run_cases(cases, {}, 3, output, answer)
            rows = json.loads(output.read_text(encoding='utf-8'))
            self.assertEqual(rows[0]['result']['status'], 'error')
            self.assertEqual(rows[1]['result']['retrieved_passages'][0]['text'], 'evidence')
            with output.with_suffix('.csv').open(encoding='utf-8-sig', newline='') as handle:
                scores = list(csv.DictReader(handle))
            self.assertEqual(scores[1]['correctness'], '')
