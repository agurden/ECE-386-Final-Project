"""Interpret explicit entry terms and verified inclusive cohort labels."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, program guide discovery step.
import re

TERM = re.compile(r'\b(spring|summer|fall)\s+(20\d{2})\b', re.I)


def term_number(match):
    return int(match[2]) * 3 + {'spring': 0, 'summer': 1, 'fall': 2}[match[1].lower()]


def entry_term(question):
    # A term mentioned only as a course-offering date is not an entry cohort.
    signals = list(re.finditer(r'\b(matriculat\w*|started|entered|entering|entrants?)\b', question, re.I))
    for signal in signals:
        match = TERM.search(question[signal.end():signal.end() + 80])
        if match:
            return term_number(match)
    # Also recognize a phrase such as "Fall 2024 entrants".
    for signal in signals:
        previous = list(TERM.finditer(question[max(0, signal.start() - 40):signal.start()]))
        if previous:
            return term_number(previous[-1])
    return None


def cohort_allows(label, target):
    """Unknown labels remain eligible, not verified; filter explicit conflicts."""
    if target is None:
        return True
    match = TERM.search(label or '')
    if not match:
        return True
    boundary = term_number(match)
    if re.search(r'or\s+(later|after)|onward', label, re.I):
        return target >= boundary
    if re.search(r'or\s+(earlier|before)', label, re.I):
        return target <= boundary
    return True


def verified_ece_handbook_sources(question, sources):
    """Route explicit ECE handbook-selection requests to verified cover metadata.

    Other programs' discovered guides are not yet verified well enough for this
    routing. None means ordinary retrieval; an empty list means scope is missing.
    """
    q = question.casefold()
    ece = bool(re.search(r'\bece\b|electrical.*computer engineering', q))
    selection = bool(re.search(r'\b(which|what)\b.{0,80}\bhandbook\b', q)
                     and re.search(r'\b(use|follow|applies|applicable|choose|read|consult)\b', q))
    if not ece or not selection:
        return None
    target = entry_term(question)
    if target is None:
        return []
    return [s for s in sources if s.get('collector') == 'ece-departmental-v1'
            and s.get('pdf_page') == 1 and 'handbook' in s['title'].casefold()
            and cohort_allows(s.get('cohort'), target)]
