"""Format validated source records without asking a language model to rewrite rules."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, deterministic rule rendering.
import re


def requirement_lines(node, citation, depth=0):
    """Copy leaf qualifications and preserve nested alternative groups explicitly."""
    text, children = node['text'], node['children']
    indent = '  ' * depth
    if re.search(r', or two of the following courses:$', text, re.I):
        if len(children) != 2 or any(not c['text'].lower().startswith('one of ') for c in children):
            raise ValueError('Unrecognized alternative groups; review source')
        parent = text.split(', or two of')[0]
        return [f'{indent}- Choose EITHER {parent} OR BOTH groups below: {citation}',
                *[f'{indent}  - {c["text"]} {citation}' for c in children]]
    if text.lower().startswith('one of the following'):
        text = 'Choose ONE of the following:'
    if text.startswith('A comprehensive list'):
        text = 'Note: ' + text
    lines = [f'{indent}- {text} {citation}']
    for child in children:
        lines.extend(requirement_lines(child, citation, depth + 1))
    return lines


def render(passages):
    """Return an ordinary answer record, clearly labeled as deterministic output.

    No model call, private degree-audit inference, or benchmark question matching.
    Inputs are already scope-checked and source-hash-validated by structured.py.
    """
    if not passages:
        raise ValueError('No structured evidence to render')
    kinds = {p.get('structured_kind') for p in passages}
    supported = {'program_section', 'source_conflict', 'course_rule', 'minor_guidance', 'catalog_field_absence'}
    if not kinds <= supported:
        raise ValueError('Unsupported structured record; rebuild or review source')
    program = 'program_section' in kinds and kinds <= {'program_section', 'source_conflict'}
    if 'program_section' in kinds and not program:
        raise ValueError('Cannot combine degree and course records')
    if 'source_conflict' in kinds and not program:
        raise ValueError('Source conflict requires its program sections')
    lines = []
    partial = bool(kinds & {'minor_guidance', 'catalog_field_absence'})
    if program:
        names = {p['program_name'] for p in passages}
        if len(names) != 1:
            raise ValueError('Cannot combine different programs')
        years = {p.get('academic_year', 'unspecified-year') for p in passages if p['structured_kind'] == 'program_section'}
        if len(years) != 1:
            raise ValueError('Cannot combine different academic years')
        lines = [next(iter(names)),
                 f'Scope: the collected {next(iter(years))} Undergraduate Bulletin. Entering-year equivalence is not established; this is not a personal degree audit.']
        for i, p in enumerate(passages, 1):
            cite = f'[{i}]'
            if p['structured_kind'] == 'source_conflict':
                conflict = p['conflict']
                refs = [j for j, source in enumerate(passages, 1)
                        if source['structured_kind'] == 'program_section' and
                        source['section_node']['text'].startswith(conflict['section_prefix'])]
                if not refs:
                    raise ValueError('Source conflict lacks its corresponding requirement section')
                labels = ', '.join(str(j) for j in [*refs, i])
                lines.extend(['', f"Source difference: {conflict['message']} [{labels}]"])
                continue
            for total in p['program_totals']:
                lines.append(total['text'] + ' ' + cite)
            node, mode = p['section_node'], p['section_mode']
            if mode not in ('ALL', 'CHOOSE ONE'):
                raise ValueError('Unknown requirement operator; review source')
            instruction = 'Choose ONE listed option.' if mode == 'CHOOSE ONE' else 'Complete every required row below.'
            lines.extend(['', f"{node['text']} - {instruction} {cite}"])
            for child in node['children']:
                lines.extend(requirement_lines(child, cite))
    else:
        targets = {p['target_course'] for p in passages}
        if len(targets) != 1:
            raise ValueError('Cannot combine different target courses')
        target = next(iter(targets))
        lines = [('Partial answer - ' if partial else '') + target]
        for i, p in enumerate(passages, 1):
            cite = f'[{i}]'
            kind = p['structured_kind']
            if kind == 'course_rule':
                rule = p['rule']
                lines.append(f"{rule['label']}: {rule['expression']}. {cite}")
                lines.append(f'Scope: the collected {p.get("academic_year", "unspecified-year")} course-specific catalog field. {cite}')
            elif kind == 'minor_guidance':
                guidance = p['guidance']
                lines.append(f"{guidance['scope']} ONLY: {guidance['prerequisite']} is a prerequisite for the listed core course {target}. {cite}")
                lines.append(f'This does not establish the complete course-enrollment prerequisite list or its applicability outside that minor guidance. {cite}')
            else:
                lines.append(f'The collected catalog record has no explicitly labeled prerequisite field. This does not mean there are no prerequisites; the full enrollment requirements are not established here. {cite}')
    status = 'insufficient_evidence' if kinds == {'catalog_field_absence'} else 'answered'
    return {'answer':'\n'.join(lines), 'status':status, 'model':None,
            'answer_mode':'structured_source_rendering',
            'answer_completeness':'partial' if partial else 'source_record_with_conflict' if 'source_conflict' in kinds else 'source_record',
            'generation_seconds':0,
            'sources':[{'citation':i, **p} for i, p in enumerate(passages, 1)]}
