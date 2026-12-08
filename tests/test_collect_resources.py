"""Synthetic checks for clean, non-destructive HTML resource collection."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, resource expansion step.
import unittest
from src.collect_resources import check_url, extract_main, merge_sources


class ResourceCollectionTests(unittest.TestCase):
    # AI-generated with OpenAI Codex; see ATTRIBUTION.md, tutoring signup evidence repair.
    def test_separate_service_accordion_is_excluded_without_losing_signup_link(self):
        html = ('<main><div data-anchor-id="tutoring"><h2>Peer tutoring</h2>'
                '<a href="/tutor-enroll">Sign up</a></div>'
                '<div data-anchor-id="study-connect">Use a different form</div>'
                '<h2>Enrollment</h2><p>You must be enrolled in the course.</p></main>')
        text = extract_main(html, 'https://example.duke.edu', True,
                            exclude_selector='[data-anchor-id="study-connect"]')
        self.assertIn('https://example.duke.edu/tutor-enroll', text)
        self.assertIn('must be enrolled', text)
        self.assertNotIn('different form', text)

    def test_retains_action_links_only_when_requested_and_constrains_selector(self):
        html = '<nav>Noise</nav><div class="entry-content">Book <a href="/book">here</a><a href="javascript:bad()">bad</a><p>{{ item.name }}</p></div><aside>Unrelated</aside>'
        text = extract_main(html, 'https://example.duke.edu/help', True, '.entry-content')
        self.assertIn('https://example.duke.edu/book', text)
        self.assertNotIn('javascript:', text)
        self.assertNotIn('Unrelated', text)
        self.assertNotIn('{{', text)

    def test_separate_program_panels_are_not_lost(self):
        text = extract_main('<main><h1>Program</h1></main><div class="node--type-program node--view-mode-post-content">Required courses</div><footer>Site footer</footer>')
        self.assertIn('Required courses', text)
        self.assertNotIn('Site footer', text)

    def test_main_content_accordion_and_table_rows(self):
        html = '<header>Global menu</header><main><nav>Local menu</nav><h1>Support</h1>'
        html += '<div hidden>Important eligibility condition</div><script>tracking</script>'
        html += '<table><tr><th>Course</th><th>Service</th></tr><tr><td>ABC101</td><td>Tutoring</td></tr></table></main>'
        text = extract_main(html)
        self.assertIn('Important eligibility condition', text)
        self.assertIn('ABC101 | Tutoring', text)
        self.assertNotIn('menu', text)
        self.assertNotIn('tracking', text)

    def test_refuses_missing_main_and_external_origin(self):
        with self.assertRaises(ValueError):
            extract_main('<body>Navigation only</body>')
        with self.assertRaises(ValueError):
            check_url('https://duke.edu.example.org/')

    def test_merging_preserves_bulletin_and_replaces_matching_id(self):
        existing = [{'source_id':'bulletin', 'title':'Preserve'}, {'source_id':'arc', 'title':'Old'}]
        additions = [{'source_id':'arc', 'title':'New'}]
        self.assertEqual(merge_sources(existing, additions), [existing[0], additions[0]])


if __name__ == '__main__':
    unittest.main()
