"""Conversation boundaries with synthetic results; these do not grade Gemma quality."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, terminal conversation.
import io
import json
import unittest
from unittest.mock import patch

from src.chat import ChatSession, rewrite_question, run_chat, MAX_HISTORY_CHARS

CONFIG = {'model': 'fixture', 'base_url': 'http://127.0.0.1:11434', 'options': {}}


def answer(question, config, top_k):
    return {'answer': 'Synthetic answer with an intentionally unsupported prior claim [1].',
            'status': 'answered', 'sources': []}


class ChatTests(unittest.TestCase):
    @patch('src.chat.answer_question', side_effect=answer)
    @patch('src.chat.rewrite_question', return_value='How do Duke students sign up for tutoring?')
    def test_followup_uses_question_history_and_fresh_answer_pipeline(self, rewrite, rag):
        session = ChatSession(CONFIG, top_k=5)
        session.ask('Where can I get tutoring?')
        rewrite.assert_not_called()
        result = session.ask('How do I sign up?')
        self.assertEqual(rag.call_args.args, ('How do Duke students sign up for tutoring?', CONFIG, 5))
        self.assertNotIn('unsupported prior claim', json.dumps(rewrite.call_args.args[1]))
        self.assertEqual(result['original_question'], 'How do I sign up?')
        self.assertEqual(result['resolved_question'], rag.call_args.args[0])

    @patch('src.chat.answer_question', side_effect=answer)
    @patch('src.chat.rewrite_question', return_value=None)
    def test_ambiguous_reference_does_not_retrieve_or_generate(self, rewrite, rag):
        session = ChatSession(CONFIG)
        session.ask('Compare tutoring and writing support.')
        result = session.ask('Where is it?')
        self.assertEqual(rag.call_count, 1)
        self.assertEqual(result['status'], 'needs_clarification')
        self.assertEqual(result['sources'], [])

    @patch('src.chat.answer_question', side_effect=answer)
    @patch('src.chat.rewrite_question', side_effect=lambda q, h, c: q)
    def test_bounded_history_clear_and_session_isolation(self, rewrite, rag):
        session = ChatSession(CONFIG)
        for i in range(6):
            session.ask(f'What is support service number {i}?')
        self.assertEqual(len(session.turns), 3)
        self.assertLessEqual(len(json.dumps(session.question_history(), ensure_ascii=False)), MAX_HISTORY_CHARS)
        self.assertEqual(ChatSession(CONFIG).turns, [])
        session.clear()
        rewrite.reset_mock()
        session.ask('What is ECE 110L?')
        rewrite.assert_not_called()

    @patch('src.chat.answer_question', side_effect=answer)
    @patch('src.chat.rewrite_question', side_effect=RuntimeError('synthetic rewrite failure'))
    def test_error_leaves_prior_history_intact(self, rewrite, rag):
        session = ChatSession(CONFIG)
        session.ask('Where is tutoring?')
        with self.assertRaises(RuntimeError):
            session.ask('How do I book?')
        self.assertEqual(len(session.turns), 1)
        self.assertEqual(rag.call_count, 1)

    @patch('src.chat.answer_question', side_effect=answer)
    @patch('src.chat.rewrite_question')
    def test_explicit_private_record_request_cannot_be_rewritten_away(self, rewrite, rag):
        session = ChatSession(CONFIG)
        session.ask('What is the GPA policy?')
        session.ask('What is my GPA?')
        rewrite.assert_not_called()
        self.assertEqual(rag.call_args.args[0], 'What is my GPA?')

    def test_rewriter_rejects_bad_structure_and_unfinished_output(self):
        for body in (
            {'done': False},
            {'done': True, 'message': {'content': '{"question":"x","needs_clarification":"false"}'}},
            {'done': True, 'message': {'content': '{"question":"","needs_clarification":false}'}},
        ):
            with self.subTest(body=body), patch('src.chat.urlopen', return_value=io.StringIO(json.dumps(body))):
                with self.assertRaises(RuntimeError):
                    rewrite_question('How?', [{'question': 'Prior question'}], CONFIG)

    def test_rewriter_payload_contains_intent_only_and_preserves_answer_options(self):
        body = {'done': True, 'message': {'content': json.dumps(
            {'question': 'Where can I reset my NetID password?', 'needs_clarification': False})}}
        config = {**CONFIG, 'options': {'num_predict': 1024, 'temperature': 0}}
        with patch('src.chat.urlopen', return_value=io.StringIO(json.dumps(body))) as http:
            resolved = rewrite_question('Where can I reset my NetID password?', [], config)
        payload = json.loads(http.call_args.args[0].data)
        self.assertIn('NetID', resolved)
        self.assertEqual(config['options']['num_predict'], 1024)
        self.assertEqual(payload['options']['num_predict'], 384)

    def test_context_budget_drops_whole_old_turns(self):
        session = ChatSession(CONFIG)
        session.turns = [{'question': str(i) + 'q'*799, 'resolved_question': 'r'*600}
                         for i in range(3)]
        history = session.question_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]['question'], session.turns[1]['question'])
        self.assertEqual(history[-1]['resolved_question'], 'r'*600)

    def test_oversized_and_empty_input_do_not_call_models_or_change_history(self):
        session = ChatSession(CONFIG)
        with patch('src.chat.answer_question') as rag, patch('src.chat.rewrite_question') as rewrite:
            for question in (' ', 'q'*801, 'q '*101):
                with self.assertRaises(ValueError):
                    session.ask(question)
        rag.assert_not_called()
        rewrite.assert_not_called()
        self.assertEqual(session.turns, [])

    @patch('src.chat.answer_question', side_effect=answer)
    def test_terminal_commands_and_eof(self, rag):
        session = ChatSession(CONFIG)
        prompts = iter(['', 'Where is tutoring?', '/history', '/clear', '/history', '/exit'])
        displayed = []
        run_chat(session, lambda _: next(prompts), displayed.append)
        self.assertEqual(rag.call_count, 1)
        self.assertEqual(session.turns, [])
        self.assertTrue(any('You: Where is tutoring?' in text for text in displayed))
        self.assertIn('No recent turns.', displayed)
        with patch('builtins.input', side_effect=EOFError):
            run_chat(session, lambda _: (_ for _ in ()).throw(EOFError()), displayed.append)
        self.assertIn('\nChat ended.', displayed)


if __name__ == '__main__':
    unittest.main()
