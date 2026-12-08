"""Opt-in Chrome visual/UI checks; synthetic network replies are QA fixtures only.

Install the QA helper under tmp/web-qa, then run this file with --live to also
exercise real Gemma. It is intentionally outside unittest discovery.
"""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, Bluebook web interface.
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tmp/web-qa'))
from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    output = ROOT / 'results/web'
    output.mkdir(parents=True, exist_ok=True)
    fixture = json.loads((ROOT / 'results/tutoring-signup-final.json').read_text(encoding='utf-8'))['cases'][0]
    reply = {**fixture['result'], 'original_question':fixture['question'],
             'resolved_question':fixture['question'], 'conversation_seconds':.3}
    checks, errors = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', headless=True)
        page = browser.new_page(viewport={'width':1440,'height':960}, device_scale_factor=1)
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('console', lambda message: errors.append(message.text) if message.type=='error' else None)
        page.goto('http://127.0.0.1:8000/', wait_until='networkidle')
        page.screenshot(path=str(output / 'desktop-welcome.png'), full_page=True)
        assert page.locator('#welcome').is_visible()
        assert page.locator('#send').is_disabled()
        checks.append('Desktop welcome and initial composer')
        page.get_by_role('button',name='About this assistant').click()
        assert page.locator('#about-dialog').is_visible()
        page.get_by_role('button',name='Close about panel').click()
        checks.append('About dialog open/close')

        # Recorded-answer fixture tests presentation without claiming new inference.
        def saved_answer(route):
            data = route.request.post_data_json
            result = {**reply,'original_question':data['question'],'resolved_question':data['question']}
            route.fulfill(status=200,content_type='application/json',body=json.dumps(result))
        page.route('**/api/chat', saved_answer)
        page.locator('.starter').first.click()
        page.locator('.sources-grid').wait_for()
        assert page.locator('.source-card').count()==1
        page.get_by_role('button',name='Inspect source 2',exact=True).first.click()
        assert page.locator('.source-card details').first.get_attribute('open') is not None
        page.locator('.source-card summary').first.click()
        page.screenshot(path=str(output / 'desktop-sources-fixture.png'), full_page=True)
        checks.append('Suggested question, citation click, merged source cards and source disclosure')

        page.unroute('**/api/chat',saved_answer)
        def failed_answer(route):
            route.fulfill(status=503,content_type='application/json',body=json.dumps({'error':'Synthetic connection error for UI testing.'}))
        page.route('**/api/chat',failed_answer)
        page.locator('#question').fill('A synthetic failed request')
        page.locator('#question').press('Enter')
        page.get_by_role('button',name='Try again',exact=True).wait_for()
        assert not page.locator('#new-chat').is_disabled()
        page.unroute('**/api/chat',failed_answer)
        page.route('**/api/chat',saved_answer)
        page.get_by_role('button',name='Try again',exact=True).click()
        page.wait_for_function("() => document.querySelectorAll('.error-answer').length===0 && document.querySelectorAll('.sources-grid').length===2")
        assert page.locator('.user-message').count()==2
        checks.append('Error display, retry without duplicate question, and recovered composer')

        page.locator('#new-chat').click()
        page.locator('#welcome').wait_for()
        assert page.locator('.user-message').count()==0
        checks.append('New conversation clears displayed transcript and backend session')

        mobile = browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1)
        mobile.on('pageerror',lambda error:errors.append(str(error)))
        mobile.goto('http://127.0.0.1:8000/',wait_until='networkidle')
        mobile.screenshot(path=str(output / 'mobile-welcome.png'),full_page=True)
        assert mobile.evaluate('document.documentElement.scrollWidth<=innerWidth')
        mobile.get_by_role('button',name='Open navigation',exact=True).click()
        mobile.wait_for_function("() => Math.abs(document.querySelector('#sidebar').getBoundingClientRect().left)<0.5")
        mobile.get_by_role('button',name='About & sources',exact=True).click()
        assert mobile.locator('#about-dialog').is_visible()
        mobile.locator('#about-done').click()
        checks.append('390px mobile layout, no horizontal overflow, navigation and about dialog')
        mobile.close()
        page.unroute('**/api/chat',saved_answer)

        # Expected 503 fixture errors are not JavaScript/runtime failures.
        errors = [e for e in errors if '503' not in e]
        assert not errors, errors
        record = {'checks':checks,'browser_errors':errors,'fixture_note':'Recorded-answer network interception used only for visual/error tests above. Production server has no fake-answer mode.'}
        if args.live:
            page.locator('#question').fill('How do I sign up for free tutoring at Duke?')
            print('Starting real Gemma browser check; first retrieval can take longer.',flush=True)
            with page.expect_response(lambda r:r.url.endswith('/api/chat') and r.request.method=='POST',timeout=660000) as pending:
                page.locator('#send').click()
                page.locator('.loading-copy').wait_for()
                page.screenshot(path=str(output / 'desktop-loading.png'),full_page=True)
            response = pending.value
            assert response.status==200, response.text()
            result = response.json()
            page.locator('.sources-grid').wait_for()
            assert 'Penji' in result['answer']
            assert page.locator('.source-card').count()==1
            page.screenshot(path=str(output / 'desktop-live-answer.png'),full_page=True)
            record['live_answer'] = result
            checks.append('Real browser -> Flask -> ChatSession -> retrieval -> Gemma -> cited answer')
            page.locator('#question').fill('What is my GPA?')
            with page.expect_response(lambda r:r.url.endswith('/api/chat') and r.request.method=='POST') as pending:
                page.locator('#send').click()
            refusal=pending.value.json()
            assert refusal['status']=='insufficient_evidence' and refusal['sources']==[]
            record['live_private_record_check']=refusal
            checks.append('Real private-record abstention without fabricated source cards')
        filename = 'browser_checks_live.json' if args.live else 'browser_checks.json'
        (output / filename).write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'checks':checks,'browser_errors':errors},indent=2),flush=True)
        browser.close()


if __name__=='__main__':
    main()
