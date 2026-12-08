"""Checks for retrieval safeguards without downloading a model."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, embedding retrieval step.
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from src.retrieve import build_index, check_lengths, search, select_evidence, course_codes, _search_resources, fingerprint


class RetrievalTests(unittest.TestCase):
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, degree-breakdown context.
    def test_general_graduation_uses_complete_school_policies_not_incidental_totals(self):
        chunks = [
            {'source_id':'arts', 'chunk_id':'arts:0', 'catalog_kind':'policy',
             'catalog_heading':'Course Credits Requirement for Arts',
             'text':'For graduation students need course credits. Opening total and scope.'},
            {'source_id':'arts', 'chunk_id':'arts:1', 'catalog_kind':'policy',
             'catalog_heading':'Course Credits Requirement for Arts',
             'text':'Continuation and restrictions. Arts Degree Requirements'},
            {'source_id':'eng', 'chunk_id':'eng:0', 'catalog_kind':'policy',
             'catalog_heading':'General Requirements',
             'text':'For graduation with an engineering degree, complete course credits.'},
            {'source_id':'exchange', 'chunk_id':'exchange:0', 'catalog_kind':'policy',
             'catalog_heading':'Lunar Exchange Program', 'text':'Special transfer credit graduation restrictions.'},
        ]
        result = select_evidence('How many credits are needed to graduate?', chunks, [.1,.2,.3,1],3)
        self.assertEqual({p['source_id'] for p in result}, {'arts','eng'})
        arts = next(p for p in result if p['source_id']=='arts')
        self.assertIn('Opening total and scope.', arts['text'])
        self.assertIn('Continuation and restrictions.', arts['text'])
        self.assertEqual(len(arts['evidence_parts']),2)
        self.assertTrue(all(p['context_expanded'] for p in result))
        special = select_evidence('How many credits are needed to graduate in the Lunar Exchange Program?',
                                  chunks, [.1,.2,.3,1],3)
        self.assertIn('exchange', {p['source_id'] for p in special})

    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, degree-breakdown context.
    def test_catalog_alias_expands_requirement_section_and_matching_degree_plan(self):
        base = {'source_id':'program','catalog_kind':'program',
                'catalog_heading':'Astronomy and Navigation (BSE)'}
        chunks = [
            {**base,'chunk_id':'program:0','text':'Program Code: U-ORBIT-BSE Mission and introduction. Academic Requirements Core 7 credits'},
            {**base,'chunk_id':'program:1','text':'Electives 3 credits'},
            {'source_id':'planning','chunk_id':'planning:0','title':'ORBIT Degree Planning',
             'text':'General courses and free elective categories'},
            {'source_id':'minor','chunk_id':'minor:0','catalog_kind':'program',
             'catalog_heading':'Astronomy and Navigation Minor','text':'Program Code: U-ORBIT-MINOR Minor requirements'},
            {'source_id':'transfer','chunk_id':'transfer:0','title':'Transfer Credits','text':'Unrelated residency detail'},
        ]
        result = select_evidence('How are graduation credits broken down for an ORBIT major?',
                                 chunks,[.1,.2,.3,.99,1.0],2)
        self.assertEqual({p['source_id'] for p in result},{'program','planning'})
        program = next(p for p in result if p['source_id']=='program')
        self.assertEqual(program['text'],'Academic Requirements Core 7 credits Electives 3 credits')
        self.assertTrue(program['context_prefix_omitted'])
        self.assertEqual(program['context_section'],'Academic Requirements')
        self.assertFalse(program['context_incomplete'])
        self.assertEqual(len(program['evidence_parts']),2)

    def test_general_major_overview_avoids_unspecified_entry_cohort_when_plan_exists(self):
        chunks = [
            {'source_id':'program','chunk_id':'program:0','catalog_kind':'program',
             'catalog_heading':'Astronomy (BSE)',
             'text':'Program Code: U-ORBIT-BSE Academic Requirements Major courses'},
            {'source_id':'plan','chunk_id':'plan:0','title':'ORBIT Degree Planning',
             'text':'Degree Requirements General categories and electives'},
            {'source_id':'specific','chunk_id':'specific:0','title':'ORBIT Requirements Checksheet',
             'text':'Specific course choices','cohort':'Students matriculating Fall 2025 or later'},
            {'source_id':'transfer','chunk_id':'transfer:0','title':'Transfer credit',
             'text':'Unrelated restrictions'},
        ]
        result=select_evidence('How are graduation credits broken down for an ORBIT major?',
                               chunks,[.1,.2,1,.99],3)
        self.assertEqual({p['source_id'] for p in result},{'program','plan'})
        specific=select_evidence('I entered Fall 2026. ORBIT major degree requirements?',
                                 chunks,[.1,.2,1,.99],3)
        self.assertIn('specific', {p['source_id'] for p in specific})
        no_plan=select_evidence('How are graduation credits broken down for an ORBIT major?',
                                [chunks[0],chunks[2]],[.1,1],3)
        self.assertIn('specific', {p['source_id'] for p in no_plan})

    def test_complete_degree_plan_precedes_major_only_list_and_marketing_intro(self):
        chunks=[
            {'source_id':'major','chunk_id':'major:0','catalog_kind':'program',
             'catalog_heading':'Astronomy (BSE)',
             'text':'Program Code: U-ORBIT-BSE Academic Requirements Major courses'},
            {'source_id':'plan','chunk_id':'plan:0','title':'ORBIT Degree Planning',
             'text':'Degree Requirements General requirements, major courses and free electives'},
            {'source_id':'intro','chunk_id':'intro:0','title':'ORBIT Undergraduate Degree',
             'text':'Explore exciting opportunities in Astronomy'},
        ]
        result=select_evidence('How are graduation credits broken down for the ORBIT major?',
                               chunks,[.8,.1,1],3)
        self.assertEqual([p['source_id'] for p in result],['plan','major'])

    def test_program_alias_respects_explicit_bs_ab_and_minor_distinctions(self):
        chunks = [
            {'source_id':'bs','chunk_id':'bs:0','catalog_kind':'program','catalog_heading':'Data Science (BS)',
             'text':'Program Code: U-DS-BS Academic Requirements BS requirements'},
            {'source_id':'ab','chunk_id':'ab:0','catalog_kind':'program','catalog_heading':'Data Science (AB)',
             'text':'Program Code: U-DS-AB Academic Requirements AB requirements'},
            {'source_id':'ab-guide','chunk_id':'guide:0','title':'DS AB Degree Planning','text':'AB plan'},
        ]
        result=select_evidence('What are the DS BS degree requirements?',chunks,[.1,.99,1],1)
        self.assertEqual(result[0]['source_id'],'bs')

    def test_course_prerequisite_query_does_not_promote_entire_major(self):
        chunks = [
            {'source_id':'course','chunk_id':'course:0','title':'ZEN230L - Devices','text':'Course prerequisite list'},
            {'source_id':'program','chunk_id':'program:0','catalog_kind':'program',
             'catalog_heading':'Astronomy (BSE)','text':'Program Code: U-ZEN-BSE Academic Requirements Many courses'},
        ]
        result=select_evidence('What are the prerequisites for ZEN 230L?',chunks,[.1,1],1)
        self.assertEqual(result[0]['source_id'],'course')

    def test_generic_degree_plan_uses_opening_program_scope_and_excludes_sample_plans(self):
        chunks=[
            {'source_id':'major','chunk_id':'major:0','catalog_kind':'program',
             'catalog_heading':'Manufacturing Engineering (BSE)',
             'text':'Program Code: U-MFG-BSE Academic Requirements Major core courses'},
            {'source_id':'plan','chunk_id':'plan:0','title':'Degree Planning (BSE)',
             'text':'Manufacturing Engineering degree overview. Degree Requirements General 12 units. Departmental 10 units. Sample Programs Archived sample schedule'},
        ]
        result=select_evidence('How are MFG major graduation credits broken down?',chunks,[.3,.2],2)
        plan=next(p for p in result if p['source_id']=='plan')
        self.assertEqual(plan['text'],'Degree Requirements General 12 units. Departmental 10 units.')
        self.assertTrue(plan['context_prefix_omitted'])
        self.assertTrue(plan['context_suffix_omitted'])
        self.assertFalse(plan['context_incomplete'])

    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, retrieval resource reuse.
    def setUp(self):
        _search_resources.cache_clear()

    def tearDown(self):
        _search_resources.cache_clear()

    def cached_search_fixture(self, root, model_name='fixture-model'):
        chunks, index = root / 'chunks.jsonl', root / 'index.json'
        chunks.write_text('Fixture chunk bytes', encoding='utf-8')
        metadata = [{'chunk_id':'a:0','source_id':'a','title':'Alpha','text':'Alpha evidence'},
                    {'chunk_id':'b:0','source_id':'b','title':'Beta','text':'Beta evidence'}]
        index.write_text(json.dumps({'model':model_name, 'chunks_sha256':fingerprint(chunks),
                                     'chunks':metadata,'embeddings':[[1.,0.],[0.,1.]]}), encoding='utf-8')
        model = Mock(max_seq_length=256)
        model.tokenizer.encode.return_value = [1, 2]
        return chunks, index, model

    def test_repeated_search_loads_resources_once_but_embeds_each_question(self):
        with tempfile.TemporaryDirectory() as directory:
            chunks, index, model = self.cached_search_fixture(Path(directory))
            model.encode_query.side_effect = [[1.,0.], [0.,1.]]
            with patch('src.retrieve.load_model', return_value=model) as load, \
                 patch('src.retrieve.fingerprint', wraps=fingerprint) as digest:
                first = search('Alpha?', chunks, index, 1)
                second = search('Beta?', chunks, index, 1)
            load.assert_called_once_with('fixture-model')
            self.assertEqual(digest.call_count, 1)
            self.assertEqual(model.encode_query.call_count, 2)
            self.assertEqual([first[0]['source_id'], second[0]['source_id']], ['a', 'b'])

    def test_cached_search_still_rejects_changed_chunks(self):
        with tempfile.TemporaryDirectory() as directory:
            chunks, index, model = self.cached_search_fixture(Path(directory))
            model.encode_query.return_value = [1.,0.]
            with patch('src.retrieve.load_model', return_value=model) as load:
                search('Alpha?', chunks, index)
                chunks.write_text('Changed source bytes with a different size', encoding='utf-8')
                with self.assertRaisesRegex(ValueError, 'rebuild'):
                    search('Beta?', chunks, index)
                self.assertEqual(load.call_count, 1)
                # A failed refresh must not leave the process stuck on old resources.
                payload = json.loads(index.read_text(encoding='utf-8'))
                payload['chunks_sha256'] = fingerprint(chunks)
                index.write_text(json.dumps(payload), encoding='utf-8')
                model.encode_query.return_value = [0.,1.]
                recovered = search('Beta?', chunks, index)
            self.assertEqual(load.call_count, 2)
            self.assertEqual(recovered[0]['source_id'], 'b')

    def test_valid_index_replacement_reloads_resources(self):
        with tempfile.TemporaryDirectory() as directory:
            chunks, index, model = self.cached_search_fixture(Path(directory))
            model.encode_query.return_value = [1.,0.]
            with patch('src.retrieve.load_model', return_value=model) as load:
                search('Alpha?', chunks, index)
                payload = json.loads(index.read_text(encoding='utf-8'))
                payload['model'] = 'replacement-fixture-model'
                payload['chunks'][0]['text'] = 'Updated Alpha evidence'
                index.write_text(json.dumps(payload), encoding='utf-8')
                result = search('Alpha?', chunks, index)
            self.assertEqual(load.call_count, 2)
            self.assertEqual(result[0]['text'], 'Updated Alpha evidence')

    def test_change_while_encoding_does_not_return_old_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            chunks, index, model = self.cached_search_fixture(Path(directory))
            def encode(*args, **kwargs):
                chunks.write_text('New bytes changed during query encoding', encoding='utf-8')
                return [1.,0.]
            model.encode_query.side_effect = encode
            with patch('src.retrieve.load_model', return_value=model):
                with self.assertRaisesRegex(ValueError, 'changed during'):
                    search('Alpha?', chunks, index)

    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, tutoring signup evidence repair.
    def test_service_title_keeps_later_instruction_window_above_semantic_distractor(self):
        chunks = [
            {'source_id':'form', 'chunk_id':'form:0', 'title':'Certificate application',
             'text':'Complete this application and submit it to the department.'},
            {'source_id':'service', 'chunk_id':'service:3', 'title':'Peer Tutoring',
             'text':'Log in, select the group, and confirm your enrollment.'},
        ]
        result = select_evidence('How do I join peer tutoring?', chunks, [.95, .4], 1)
        self.assertEqual(result[0]['source_id'], 'service')
        self.assertEqual(result[0]['score'], .4)  # Preserve actual cosine for audit.
        self.assertGreater(result[0]['lexical_score'], 0)

    def test_no_matching_keywords_falls_back_to_dense_order(self):
        chunks = [{'source_id':str(i), 'chunk_id':str(i), 'title':'Services',
                   'text':'Synthetic information'} for i in range(3)]
        result = select_evidence('Where is the observatory?', chunks, [.4, .9, .6], 3)
        self.assertEqual([p['chunk_id'] for p in result], ['1', '2', '0'])

    def test_exact_course_beats_semantic_distractor_and_preserves_boundaries(self):
        chunks = [
            {'source_id':'wrong', 'chunk_id':'wrong:0', 'title':'ECE230L9 - Lab', 'text':'Wrong lab'},
            {'source_id':'right', 'chunk_id':'right:0', 'title':'ECE230L - Devices', 'text':'Correct course'},
            {'source_id':'mention', 'chunk_id':'mention:0', 'title':'Handbook', 'text':'ECE230L is mentioned'},
        ]
        result = select_evidence('Describe ECE 230L', chunks, [0.99, 0.1, 0.9], 1)
        self.assertEqual(result[0]['source_id'], 'right')
        self.assertNotIn('ECE230L', course_codes('ECE230L9 ECE2300L'))

    def test_program_expansion_keeps_pages_and_avoids_other_degree(self):
        chunks = [
            {'source_id':'a', 'chunk_id':'a:0', 'catalog_kind':'program', 'catalog_heading':'Physics (BS)', 'text':'Required mechanics', 'pdf_page':10},
            {'source_id':'a', 'chunk_id':'a:1', 'catalog_kind':'program', 'catalog_heading':'Physics (BS)', 'text':'mechanics and electricity', 'pdf_page':10},
            {'source_id':'b', 'chunk_id':'b:0', 'catalog_kind':'program', 'catalog_heading':'Physics (BS)', 'text':'Two electives', 'pdf_page':11},
            {'source_id':'c', 'chunk_id':'c:0', 'catalog_kind':'program', 'catalog_heading':'Physics (AB)', 'text':'Other degree', 'pdf_page':12},
        ]
        result = select_evidence('What are the Physics BS requirements?', chunks, [0.1,0.2,0.3,0.99], 1)[0]
        self.assertEqual(result['text'], 'Required mechanics and electricity Two electives')
        self.assertEqual(result['source_id'], 'a')
        self.assertEqual([p['pdf_page'] for p in result['evidence_parts']], [10,10,11])
        self.assertFalse(result['context_incomplete'])

    def test_context_cap_is_marked_and_known_cohort_still_filtered(self):
        chunks = [{'source_id':str(i), 'chunk_id':str(i), 'catalog_kind':'program',
                   'catalog_heading':'Physics Minor', 'text':('word%d ' % i)*120} for i in range(12)]
        chunks.append({'source_id':'old', 'chunk_id':'old', 'title':'ECE110L - old',
                       'text':'Wrong cohort', 'cohort':'Students matriculating Summer 2025 or before'})
        result = select_evidence('I entered Fall 2026. Physics minor requirements?', chunks, [0.5]*12+[1.0], 1)[0]
        self.assertTrue(result['context_incomplete'])
        self.assertLessEqual(len(result['text'].split()), 1100)

    def test_unmatched_program_does_not_expand_into_irrelevant_degree(self):
        chunks = [{'source_id':'other', 'chunk_id':str(i), 'catalog_kind':'program',
                   'catalog_heading':'Chemistry (BS)', 'text':'Other course ' + str(i)} for i in range(3)]
        result = select_evidence('What are the physics minor requirements?', chunks, [1,0.9,0.8], 1)[0]
        self.assertFalse(result['context_expanded'])
        self.assertEqual(len(result['evidence_parts']), 1)

    def test_ordinary_search_retains_multiple_useful_windows_from_same_source(self):
        chunks = [{'source_id':'support', 'chunk_id':str(i), 'title':'Support',
                   'text':'Useful passage ' + str(i)} for i in range(3)]
        result = select_evidence('How can I get academic help?', chunks, [0.9,0.8,0.7], 3)
        self.assertEqual([r['chunk_id'] for r in result], ['0','1','2'])

    def test_reuses_vector_when_only_source_metadata_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            chunks, index = root / 'chunks.jsonl', root / 'index.json'
            chunks.write_text(json.dumps({'text': 'Same evidence', 'title': 'Updated title'}), encoding='utf-8')
            index.write_text(json.dumps({'model':'fixture-model', 'chunks':[{'text':'Same evidence'}],
                                         'embeddings':[[1.0, 0.0]]}), encoding='utf-8')
            model = Mock()
            model.max_seq_length = 256
            model.tokenizer.encode.return_value = [1, 2]
            with patch('src.retrieve.load_model', return_value=model):
                build_index(chunks, index, model_name='fixture-model')
            model.encode_document.assert_not_called()
            saved = json.loads(index.read_text(encoding='utf-8'))
            self.assertEqual(saved['chunks'][0]['title'], 'Updated title')
            self.assertEqual(saved['embeddings'], [[1.0, 0.0]])

    def test_rejects_corpus_changes_during_index_build(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            chunks, index = root / 'chunks.jsonl', root / 'index.json'
            chunks.write_text(json.dumps({'text': 'Original fixture'}), encoding='utf-8')
            model = Mock()
            model.max_seq_length = 256
            model.tokenizer.encode.return_value = [1, 2]

            def mutate(*args, **kwargs):
                chunks.write_text('changed', encoding='utf-8')
                return Mock()

            model.encode_document.side_effect = mutate
            with patch('src.retrieve.load_model', return_value=model):
                with self.assertRaisesRegex(ValueError, 'changed during'):
                    build_index(chunks, index)
            self.assertFalse(index.exists())

    def test_reject_changed_chunks_before_loading_model(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            chunks = root / "chunks.jsonl"
            chunks.write_text("changed", encoding="utf-8")
            index = root / "index.json"
            index.write_text(json.dumps({"chunks_sha256": "old"}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "rebuild"):
                search("question", chunks, index)

    def test_reject_silent_token_truncation(self):
        model = Mock()
        model.max_seq_length = 3
        model.tokenizer.encode.return_value = [1, 2, 3, 4]
        with self.assertRaisesRegex(ValueError, "4 tokens"):
            check_lengths(model, ["example"])

    def test_empty_question_and_invalid_k(self):
        for question, k in ((" ", 3), ("example", 0)):
            with self.assertRaises(ValueError):
                search(question, Path("unused"), Path("unused"), k)


if __name__ == "__main__":
    unittest.main()
