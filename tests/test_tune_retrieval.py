"""Do not tune on reserved questions or select from incomplete/invalid reviews."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, retrieval tuning.
import unittest
from src.tune_retrieval import summarize, validation_cases


class RetrievalTuningTests(unittest.TestCase):
    def test_reserved_cases_rejected(self):
        with self.assertRaises(ValueError):
            validation_cases([{'id':'q','split':'reserved'}],{'validation_ids':['q']})

    def fixture(self):
        rows=[{'case':{'id':'q','expected_behavior':'answer'},'top_k':k,'result':{'status':'answered'},
               'request_seconds':1,'actual_bundles':3,'message_sha256':'same'} for k in (3,5,8)]
        reviews=[{'id':'q','top_k':str(k),'correctness':'2','completeness':'2','citations':'2',
                  'behavior':'1','reviewer':'fixture'} for k in (3,5,8)]
        return rows,reviews

    def test_incomplete_review_cannot_select(self):
        rows,reviews=self.fixture()
        with self.assertRaises(ValueError):
            summarize(rows,reviews[:-1])

    def test_partial_configuration_grid_cannot_select(self):
        rows,reviews=self.fixture()
        with self.assertRaises(ValueError):
            summarize(rows[:-1],reviews[:-1])

    def test_tie_prefers_small_k_and_reports_identical_inputs(self):
        rows,reviews=self.fixture()
        result=summarize(rows,reviews)
        self.assertEqual(result['provisional_best_top_k'],3)
        self.assertEqual(result['unique_model_inputs'],1)

    def test_error_cannot_receive_passing_scores(self):
        rows,reviews=self.fixture()
        rows[0]['result']['status']='error'
        with self.assertRaises(ValueError):
            summarize(rows,reviews)

    def test_false_abstention_cannot_receive_quality_points(self):
        rows,reviews=self.fixture()
        rows[0]['result']['status']='insufficient_evidence'
        with self.assertRaises(ValueError):
            summarize(rows,reviews)
