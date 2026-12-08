"""Offline tests for the boundary between model output and displayed citations."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, local Gemma RAG step.
import json
import unittest
from unittest.mock import patch
from urllib.error import URLError
from src.answer import REFUSAL, answer_question, generate, requires_private_record, validate_answer


class AnswerTests(unittest.TestCase):
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, final codebase cleanup.
    def test_unavailable_runner_identifies_the_selected_model(self):
        config = {'model':'gemma3:12b', 'base_url':'http://127.0.0.1:11434', 'options':{}}
        passage = {'title':'Fixture', 'accessed_at':'2026-12-06', 'text':'Synthetic evidence'}
        with patch('src.answer.urlopen', side_effect=URLError('offline')):
            with self.assertRaisesRegex(RuntimeError, 'ollama pull gemma3:12b'):
                generate('Fixture question', [passage], config)

    def test_retrieval_setting_from_config_and_explicit_override(self):
        evidence = [{'chunk_id':'fixture','text':'Synthetic service evidence'}]
        config = {'model':'fixture','retrieval_top_k':5}
        with patch('src.answer.search', return_value=evidence) as search, \
             patch('src.answer.generate', return_value={'status':'answered'}):
            answer_question('Where can I get presentation help?', config)
            self.assertEqual(search.call_args.args[3], 5)
            answer_question('Where can I get presentation help?', config, top_k=3)
            self.assertEqual(search.call_args.args[3], 3)

    def test_invalid_retrieval_setting_is_rejected(self):
        for value in (0, -1, True, '5'):
            with self.assertRaises(ValueError):
                answer_question('Fixture question', {'model':'fixture','retrieval_top_k':value})

    def test_opt_in_structured_evidence_bypasses_embedding_search(self):
        evidence = [{'chunk_id':'fixture', 'text':'Synthetic structured evidence'}]
        with patch('src.answer.retrieve_structured', return_value=evidence), \
             patch('src.answer.search') as embedding, \
             patch('src.answer.generate', return_value={'status':'answered'}) as generation:
            result = answer_question('What prerequisites does ECE230L have?', {'model':'fixture','structured_pilot':True,'structured_output':'generate'})
        embedding.assert_not_called()
        self.assertEqual(generation.call_args.args[1], evidence)
        self.assertEqual(result['evidence_pipeline'], 'structured_source_pilot')

    def test_grouped_citations_resolve_all_ids_and_reject_invented_ones(self):
        result = validate_answer(json.dumps({'answer':'Supported [1, 2].', 'insufficient_evidence':False}), [{}, {}])
        self.assertEqual([s['citation'] for s in result['sources']], [1, 2])
        with self.assertRaises(ValueError):
            validate_answer(json.dumps({'answer':'Supported [1]. Invalid [1, 99].', 'insufficient_evidence':False}), [{}])

    def test_personal_records_do_not_trigger_public_lookup_or_generation(self):
        for question in ('Tell me my current grades.', 'Which credits do I still need to graduate?'):
            with patch('src.answer.search') as retrieval:
                result = answer_question(question, {'model':'fixture'})
            retrieval.assert_not_called()
            self.assertEqual(result['status'], 'insufficient_evidence')
            self.assertEqual(result['reason'], 'private_record_unavailable')

    def test_general_policies_and_lookup_instructions_remain_eligible(self):
        for question in ('How can I check my GPA?', 'What is the minimum GPA requirement?',
                         'What are my options for S/U grading?', 'Where can I find my class schedule?'):
            self.assertFalse(requires_private_record(question))

    def test_citations_resolve_to_original_metadata(self):
        passages = [{"url": "https://example.duke.edu", "text": "Synthetic fixture"}]
        result = validate_answer(json.dumps({"answer": "Fixture [1].", "insufficient_evidence": False}), passages)
        self.assertEqual(result["sources"][0]["url"], passages[0]["url"])

    def test_missing_and_invented_citations_are_rejected(self):
        for text in ("No citation.", "Wrong [2].", "Wrong [0]."):
            with self.assertRaises(ValueError):
                validate_answer(json.dumps({"answer": text, "insufficient_evidence": False}), [{}])

    def test_refusal_has_no_sources(self):
        result = validate_answer(json.dumps({"answer": "No evidence", "insufficient_evidence": True}), [{}])
        self.assertEqual(result["answer"], REFUSAL)
        self.assertEqual(result["sources"], [])

    def test_no_passages_skips_model_call(self):
        self.assertEqual(generate("Question", [], {})["status"], "insufficient_evidence")

    def test_invalid_flag_rejected(self):
        with self.assertRaises(ValueError):
            validate_answer('{"answer":"x", "insufficient_evidence":"false"}', [{}])


if __name__ == "__main__":
    unittest.main()
