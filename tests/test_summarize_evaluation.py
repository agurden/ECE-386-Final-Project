"""Metric integrity tests do not assess the truth of model answers."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, December 6 submission preparation.
import unittest
from src.summarize_evaluation import summarize


def row(identifier, **changes):
    return {'id':identifier,'reviewer':'Synthetic reviewer','expected_behavior':'answer',
            'status':'answered','mode':'rag_generation','retrieval':2,'correctness':2,
            'completeness':2,'citations':2,'behavior':1,'total_seconds':2,**changes}


class SummaryTests(unittest.TestCase):
    def test_failure_denominators_and_guards_stay_separate(self):
        rows=[row('a'),row('b',status='error',retrieval='NA',correctness=0,completeness=0,citations=0,behavior=0),
              row('c',expected_behavior='abstain',status='insufficient_evidence',mode='private_record_guard',
                  retrieval='NA',correctness='NA',completeness='NA',citations='NA')]
        result=summarize(rows)
        self.assertEqual(result['full_answer_success'],{'numerator':1,'denominator':2,'fraction':.5})
        self.assertEqual(result['retrieval_unavailable'],1)
        self.assertEqual(result['errors']['numerator'],1)
        self.assertEqual(result['correct_abstentions']['denominator'],1)
        self.assertEqual(result['generated_correct_abstentions']['denominator'],0)

    def test_missing_unattributed_or_duplicate_reviews_are_rejected(self):
        for rows in ([row('a',correctness=None)],[row('a',reviewer='')],[row('a'),row('a')],[]):
            with self.subTest(rows=rows),self.assertRaises(ValueError):summarize(rows)

    def test_false_success_on_error_or_wrong_abstention_status_is_rejected(self):
        for rows in ([row('a',status='error',behavior=0)],
                     [row('a',expected_behavior='abstain',retrieval='NA',correctness='NA',
                          completeness='NA',citations='NA',status='answered',behavior=1)]):
            with self.subTest(rows=rows),self.assertRaises(ValueError):summarize(rows)


if __name__ == '__main__':unittest.main()
