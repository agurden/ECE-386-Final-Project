"""Frozen-evidence trials must isolate generation and preserve failed evidence."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, answer-instruction experiment.
import unittest
from unittest.mock import patch
from src.evaluate_prompt import replay


class PromptReplayTests(unittest.TestCase):
    def test_passages_preserved_when_generation_fails(self):
        row = {'case': {'question': 'fixture'}, 'result': {'retrieved_passages': [{'text':'evidence'}], 'retrieved_chunks':['a']}}
        with patch('src.evaluate_prompt.generate', side_effect=RuntimeError('fixture failure')) as model:
            result = replay(row, {'system_prompt':'trial', 'model':'comparison-model'})
        self.assertEqual(model.call_args.args[1], row['result']['retrieved_passages'])
        self.assertEqual(model.call_args.args[2]['model'], 'comparison-model')
        self.assertEqual(result['status'], 'error')
        self.assertEqual(result['retrieved_passages'], row['result']['retrieved_passages'])

    def test_deterministic_baseline_reuse_is_labeled_and_skips_model(self):
        row = {'result': {'reason':'private_record_unavailable', 'status':'insufficient_evidence'}}
        with patch('src.evaluate_prompt.generate') as model:
            result = replay(row, {})
        model.assert_not_called()
        self.assertEqual(result['evaluation_mode'], 'reused_deterministic_baseline')
