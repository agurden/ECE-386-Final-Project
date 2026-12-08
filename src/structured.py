"""Compile a bounded source-structure pilot, then retrieve its scoped evidence.

This is deterministic source preparation/routing, not a learned retriever or an
answer lookup table. Evidence can be rendered directly or passed to Gemma.
"""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, structured evidence pilot.
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LEVEL = {'•': 1, '◦': 2, '▪': 3}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def outline(documents):
    """Retain bullet levels, line spans, and wrapped lines across source pages."""
    roots, stack, totals = [], {}, []
    active = False
    for source_id, text in documents:
        for number, raw in enumerate(text.splitlines(), 1):
            line = raw.strip()
            if line == 'Academic Requirements':
                active = True
                continue
            if line in ('Areas of Concentration', 'Departmental Graduation with Distinction'):
                return roots, totals
            if not active or not line or line.startswith('2026-27 Undergraduate Bulletin:'):
                continue
            span = {'source_id': source_id, 'line': number}
            if line[0] in LEVEL:
                level = LEVEL[line[0]]
                node = {'text': line[1:].strip(), 'children': [], 'spans': [span]}
                if level == 1:
                    roots.append(node)
                else:
                    if level - 1 not in stack:
                        raise ValueError('Missing parent bullet; refuse flattened hierarchy')
                    stack[level - 1]['children'].append(node)
                stack = {k: v for k, v in stack.items() if k < level}
                stack[level] = node
            elif stack:
                last = stack[max(stack)]
                last['text'] += ' ' + line
                last['spans'].append(span)
            else:
                totals.append({'text': line, 'spans': [span]})
    return roots, totals


def render_node(node, depth=0, mode=None):
    text, children = node['text'], node['children']
    # This rule is syntactic and applies only to two explicitly named child groups.
    if re.search(r', or two of the following courses:$', text, re.I):
        if len(children) != 2 or any(not c['text'].lower().startswith('one of ') for c in children):
            raise ValueError('Ambiguous two-group alternative; review source')
        first = text.split(', or two of')[0]
        choices = ' AND '.join('(' + c['text'] + ')' for c in children)
        return ['  ' * depth + '- EITHER ' + first + ' OR BOTH: ' + choices]
    if text.lower().startswith('one of the following'):
        mode = 'CHOOSE ONE'
    line = '  ' * depth + '- ' + text + (f' [{mode} child rows]' if children and mode else '')
    lines = [line]
    for child in children:
        lines.extend(render_node(child, depth + 1))
    return lines


def prerequisite_field(text):
    """Extract only the requested course's own labeled prerequisite sentence."""
    joined = ' '.join(text.split())
    match = re.search(r'\b(Prerequisite/corequisite|Prerequisites?|Corequisites?):\s*([^.]*)\.', joined, re.I)
    if not match:
        return None
    return {'label': match[1], 'expression': match[2].strip(), 'source_quote': match[0]}


def node_sources(node):
    ids = [span['source_id'] for span in node['spans']]
    for child in node['children']:
        ids.extend(node_sources(child))
    return list(dict.fromkeys(ids))


def node_text(node):
    return ' '.join([node['text'], *[node_text(child) for child in node['children']]])


def course_list_difference(book_text, department_text):
    """Compare explicitly written course IDs, not implicit numeric alternatives."""
    identifiers = lambda text: set(re.findall(r'\bCOMPSCI\s*(\d{3}[A-Z]{0,2})\b', text))
    return identifiers(book_text) != identifiers(department_text)


def build(root=ROOT):
    seeds = json.loads((root / 'data/structured_pilot_seeds.json').read_text(encoding='utf-8'))
    inventory = {s['source_id']: s for s in json.loads((root / 'data/sources.json').read_text(encoding='utf-8'))}
    used = set(seeds['courses'].values()) | set(seeds['program']['source_ids']) | {seeds['program']['logic_reference'], seeds['minor_guidance']}
    sources, texts = {}, {}
    for sid in sorted(used):
        source = inventory[sid]
        path = (root / 'data/raw' / source['file']).resolve()
        if not path.is_relative_to((root / 'data/raw').resolve()):
            raise ValueError('Source path escapes raw directory')
        texts[sid] = path.read_text(encoding='utf-8')
        sources[sid] = {**source, 'text_sha256': sha(path)}
    spec = seeds['program']
    if any(sources[sid].get('catalog_heading') != spec['name'] for sid in spec['source_ids']):
        raise ValueError('Program source heading mismatch')
    tree, totals = outline([(sid, texts[sid]) for sid in spec['source_ids']])
    if len(tree) != len(spec['section_modes']):
        raise ValueError('Unexpected program sections; review parser')
    logic = texts[spec['logic_reference']]
    if 'Systems Course (1 unit) - one of the following:' not in logic:
        raise ValueError('Missing explicit one-of systems clarification')
    program_lines = ['2026-27 bulletin requirements; academic-year snapshot, not a personal degree audit.',
                     'All requirement sections below apply together. Nested alternatives retain their groups.']
    program_lines.extend(t['text'] for t in totals)
    sections = []
    for number, node in enumerate(tree):
        keys = [name for name in spec['section_modes'] if node['text'].startswith(name + ' (')]
        if len(keys) != 1:
            raise ValueError('Unknown section logic; review source')
        lines = render_node(node, mode=spec['section_modes'][keys[0]])
        program_lines.extend(lines)
        prefix = ['Computer Science (BS), 2026-27 bulletin requirement section.']
        if number == 0:
            prefix.extend(t['text'] for t in totals)
        sections.append({'source_ids':node_sources(node), 'text':'\n'.join(prefix + lines),
                         'node':node, 'mode':spec['section_modes'][keys[0]]})
    guidance = texts[seeds['minor_guidance']]
    start = guidance.index('Core Courses\n')
    end = guidance.index('Upper-Level Courses\n', start)
    core = guidance[start:end]
    relation = re.search(r'ECE\s*(\d{3}[A-Z]{0,2}) is a prerequisite for the other core courses', core)
    if not relation:
        raise ValueError('Missing minor prerequisite statement')
    codes = re.findall(r'(?:ECE\s*)?(\d{3}[A-Z]{0,2})\b', core.split('Important Notes')[0])
    minor_targets = {'ECE' + c for c in codes} - {'ECE' + relation[1]}
    courses = {}
    for code, sid in seeds['courses'].items():
        if not sources[sid].get('catalog_heading', '').startswith(code + ' - '):
            raise ValueError('Course target/source mismatch')
        courses[code] = {'source_id': sid, 'explicit': prerequisite_field(texts[sid]),
                         'minor_guidance_source_id': seeds['minor_guidance'] if code in minor_targets else None}
    payload = {'schema_version': 1, 'review_status': 'AI-derived; student review pending',
               'seeds_sha256': sha(root / 'data/structured_pilot_seeds.json'), 'sources': sources,
               'program': {'name': spec['name'], 'source_ids': spec['source_ids'],
                           'tree': tree, 'totals': totals, 'text': '\n'.join(program_lines), 'sections':sections,
                           'logic_reference': spec['logic_reference'],
                           'scope_note': '2026-27 bulletin only; not an entering-year equivalence or personal audit. Department page used only to verify group operators, not to substitute different AI elective lists.'},
               'courses': courses}
    payload['minor_guidance'] = {'source_id':seeds['minor_guidance'],
                                'scope':seeds['minor_guidance_scope'],
                                'prerequisite':'ECE ' + relation[1],
                                'source_quote':relation[0]}
    ai_nodes = [n for n in tree if n['text'].startswith('Artificial Intelligence Core Course (')]
    start = logic.index('Artificial Intelligence Core Course (1 unit)')
    end = logic.index('Electives (4 units)', start)
    payload['program']['conflicts'] = []
    if len(ai_nodes) != 1:
        raise ValueError('Missing unique AI requirement section; review source')
    if course_list_difference(node_text(ai_nodes[0]), logic[start:end]):
        payload['program']['conflicts'].append({
            'section_prefix':'Artificial Intelligence Core Course',
            'other_source_id':spec['logic_reference'],
            'book_source_ids':node_sources(ai_nodes[0]),
            'message':'The collected departmental AI course list differs from the bulletin list. This answer follows the bulletin; entering-year applicability is unresolved.'})
    destination = root / 'data/structured/pilot.json'
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return payload


def retrieve(question, root=ROOT):
    """Return None outside the bounded pilot; never infer historical applicability."""
    q = question.casefold()
    prereq = bool(re.search(r'pre[ -]?req|corequisit', q))
    codes = set(re.findall(r'\bece\s*(\d{3}[a-z]{0,2})\b', q))
    program = bool(re.search(r'computer science|\bcompsci\b', q) and
                   re.search(r'\bbs\b|bachelor of science', q) and
                   re.search(r'require|required', q) and not re.search(r'\bminor|certificate|concentration\b', q))
    if not (program or (prereq and len(codes) == 1)):
        return None
    if any(year not in ('2026', '2027') for year in re.findall(r'\b20\d{2}\b', q)):
        return None
    ranges = re.findall(r'\b(20\d{2})\s*[-–]\s*((?:20)?\d{2})\b', q)
    if any((start, end if len(end) == 4 else '20' + end) != ('2026', '2027') for start, end in ranges):
        return None
    if re.search(r'\b20\d{2}\b', q) and not ranges:
        return None
    if re.search(r'matriculat|entered|started duke|entering|entrants', q):
        return None
    seeds = json.loads((root / 'data/structured_pilot_seeds.json').read_text(encoding='utf-8'))
    code = 'ECE' + next(iter(codes)).upper() if codes else None
    if not program and code not in seeds.get('courses', {}):
        return None
    path = root / 'data/structured/pilot.json'
    if not path.exists():
        raise ValueError('Build structured pilot first: python src/structured.py build')
    data = json.loads(path.read_text(encoding='utf-8'))
    if not program and code not in data['courses']:
        return None
    if sha(root / 'data/structured_pilot_seeds.json') != data['seeds_sha256']:
        raise ValueError('Structured seeds changed; rebuild the pilot')
    for source in data['sources'].values():
        if sha(root / 'data/raw' / source['file']) != source['text_sha256']:
            raise ValueError('Structured source changed; rebuild the pilot')

    def passage(sid, text, scope, parts=None):
        source = data['sources'][sid]
        return {**source, 'chunk_id': 'structured:' + sid, 'text': text,
                'scope_note': scope, 'context_incomplete': False,
                'retrieval_method': 'structured_source_pilot', 'evidence_parts': parts or []}

    if program:
        p = data['program']
        if 'sections' not in p:
            raise ValueError('Older structured artifact; rebuild the pilot')
        results = []
        for number, section in enumerate(p['sections']):
            if 'node' not in section or 'mode' not in section:
                raise ValueError('Older structured artifact; rebuild the pilot')
            parts = [{key:data['sources'][sid][key] for key in ('source_id','url','pdf_url','pdf_page')
                      if key in data['sources'][sid]} for sid in section['source_ids']]
            item = passage(section['source_ids'][0], section['text'], p['scope_note'], parts)
            item['chunk_id'] = f'structured:csbs:{number}'
            item.update(structured_kind='program_section', program_name=p['name'],
                        section_node=section['node'], section_mode=section['mode'],
                        program_totals=p['totals'] if number == 0 else [])
            results.append(item)
        for number, conflict in enumerate(p.get('conflicts', [])):
            item = passage(conflict['other_source_id'], conflict['message'],
                           'Source-list difference only; do not merge departmental choices into the bulletin list.')
            item.update(structured_kind='source_conflict', program_name=p['name'], conflict=conflict)
            item['chunk_id'] = f'structured:csbs:conflict:{number}'
            results.append(item)
        return results
    record = data['courses'][code]
    if record['explicit']:
        rule = record['explicit']
        label = rule['label'].casefold()
        timing = 'before or alongside' if '/' in label else 'alongside' if label.startswith('corequisit') else 'before'
        text = f"Target course: {code}\nRelationship type: {rule['label']}\nRequired {timing} target course: {rule['expression']}.\nVerbatim source field: {rule['source_quote']}"
        item = passage(record['source_id'], text, 'Course-specific catalog field; preserve prerequisite versus prerequisite/corequisite label and every alternative.')
        item.update(structured_kind='course_rule', target_course=code, rule=rule)
        return [item]
    passages = []
    if record['minor_guidance_source_id']:
        sid = record['minor_guidance_source_id']
        if 'minor_guidance' not in data:
            raise ValueError('Older structured artifact; rebuild the pilot')
        guidance = data['minor_guidance']
        text = f"Target course: {code}\nScope: {guidance['scope']}, not a complete course-enrollment rule.\nThe target is listed among ECE core courses. Source statement: {guidance['source_quote']}.\nDerived scoped relationship: prerequisite {guidance['prerequisite']} -> target {code}.\nCompleteness: partial; this source does not establish all enrollment requirements."
        item = passage(sid, text, 'ECE minor guidance only; do not generalize to a complete prerequisite list.')
        item.update(structured_kind='minor_guidance', target_course=code, guidance=guidance)
        passages.append(item)
    item = passage(record['source_id'], f'Target course: {code}\nThe complete collected course description has no explicitly labeled prerequisite field. This absence does not establish that the course has no prerequisites.', 'Catalog field absence, not a no-prerequisites assertion.')
    item.update(structured_kind='catalog_field_absence', target_course=code)
    passages.append(item)
    return passages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['build', 'show'])
    parser.add_argument('question', nargs='?')
    args = parser.parse_args()
    if args.command == 'build':
        result = build()
        print(f"Built one program and {len(result['courses'])} course records; student review pending.")
    else:
        if not args.question:
            parser.error('show requires a question')
        passages = retrieve(args.question)
        print('Structured evidence only; no language model was called.')
        if passages is None:
            print('Outside the bounded pilot; ordinary retrieval would handle this question.')
        for i, p in enumerate(passages or [], 1):
            print(f"\n[{i}] {p['title']}\n{p['scope_note']}\n{p['text']}\n{p['url']}")
            if p.get('pdf_url'):
                print(f"PDF: {p['pdf_url']}#page={p['pdf_page']}")


if __name__ == '__main__':
    main()
