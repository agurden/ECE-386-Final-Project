"""Restore source list structure only when it matches the retrieved words exactly."""
# AI-generated with OpenAI Codex; see ATTRIBUTION.md, ECE overview and active-server fix.
import hashlib
from pathlib import Path
import re

from bs4 import BeautifulSoup, Comment, NavigableString


def normalized(text):
    return ' '.join(text.split())


def select_overview_context(question, passages):
    """Prefer a complete degree overview for one broad, unspecified-cohort request.

    A catalog major component can use a different grouping from the whole degree.
    This optional selection uses document metadata, never stored policy counts.
    Specific courses, comparisons and explicit cohorts retain their evidence.
    """
    if (not re.search(r'\b(?:major|degree)\b', question, re.I) or
        not re.search(r'\b(?:requirements?|required|breakdown|broken\s+down|overview|core|curriculum)\b', question, re.I) or
        re.search(r'\b(?:compare|comparison|versus|vs|both)\b|\b(?:fall|summer|spring)\s+20\d{2}\b', question, re.I) or
        re.search(r'\b[A-Za-z&]{2,12}\s*\d{2,3}[A-Za-z]{0,2}\b', question)):
        return passages
    headings = {p['catalog_heading'] for p in passages
                if p.get('catalog_kind') == 'program' and p.get('catalog_heading')}
    if len(headings) > 1:
        return passages
    overviews = [p for p in passages if p.get('context_section') == 'Degree Requirements'
                 and not p.get('context_incomplete')
                 and not re.search(r'\b(?:fall|summer|spring)\s+20\d{2}\b', p.get('cohort', ''), re.I)]
    return overviews[:1] or passages


def render_blocks(node, depth=0):
    """Keep nested HTML lists as nested plain-text bullets without interpreting policy."""
    if isinstance(node, Comment):
        return ''
    if isinstance(node, NavigableString):
        return normalized(str(node))
    if node.name in ('ul', 'ol'):
        return '\n'.join(render_blocks(item, depth) for item in node.find_all('li', recursive=False))
    if node.name == 'li':
        lines, inline = [], []
        for child in node.children:
            if getattr(child, 'name', None) in ('ul', 'ol'):
                if inline:
                    lines.append('  ' * depth + '- ' + normalized(' '.join(inline)))
                    inline = []
                lines.append(render_blocks(child, depth + 1))
            elif not isinstance(child, Comment):
                inline.append(child.get_text(' ', strip=True) if hasattr(child, 'get_text') else str(child))
        if normalized(' '.join(inline)):
            lines.append('  ' * depth + '- ' + normalized(' '.join(inline)))
        return '\n'.join(lines)
    if node.name in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
        return normalized(node.get_text(' ', strip=True))
    return '\n\n'.join(text for child in node.children if (text := render_blocks(child, depth)))


def restore_html_section(passage, html):
    """Fallback unchanged on changed source content or unsupported document layout."""
    heading = passage.get('context_section')
    if not heading:
        return passage
    soup = BeautifulSoup(html, 'html.parser')
    for node in soup.select('h1,h2,h3,h4,h5,h6'):
        if normalized(node.get_text(' ', strip=True)) != heading:
            continue
        toggle = node.find_parent(attrs={'aria-controls': True})
        region = soup.find(id=toggle['aria-controls']) if toggle else None
        if region is None:
            continue
        original = normalized(passage['text'])
        if normalized(heading + ' ' + region.get_text(' ', strip=True)) != original:
            continue
        formatted = heading + '\n\n' + render_blocks(region)
        without_bullets = re.sub(r'^\s*- ', '', formatted, flags=re.M)
        if normalized(without_bullets) != original:
            continue
        return {**passage, 'text': formatted, 'context_layout': 'verified_html_lists',
                'context_layout_sha256': hashlib.sha256(html.encode('utf-8')).hexdigest()}
    return passage


def restore_context_layout(passages, inventory, raw_dir=Path('data/raw')):
    """Use local HTML sidecars only; never fetch or add unindexed source facts."""
    sources = {source['source_id']: source for source in inventory}
    root = Path(raw_dir).resolve()
    restored = []
    for passage in passages:
        result = passage
        source = sources.get(passage.get('source_id'))
        if source and passage.get('context_section'):
            path = (root / source['file']).with_suffix('.html').resolve()
            if path.is_relative_to(root) and path.is_file():
                result = restore_html_section(passage, path.read_text(encoding='utf-8'))
        restored.append(result)
    return restored
