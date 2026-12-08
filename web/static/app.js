// AI-generated with OpenAI Codex; see ATTRIBUTION.md, Bluebook web interface.
// Model/source text is rendered with DOM text nodes, never injected as HTML.
'use strict';
const $ = id => document.getElementById(id);
const state = { session: null, starting: null, busy: false, messageCount: 0, hasConversation: false };

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}
function icon(name) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('aria-hidden', 'true');
  const use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
  use.setAttribute('href', `/static/icons.svg#${name}`);
  svg.append(use);
  return svg;
}
function safeURL(value) {
  try {
    const url = new URL(value);
    return url.protocol === 'https:' && !url.username && !url.password ? url.href : null;
  } catch { return null; }
}
function alertPage(message = '') {
  $('page-alert').textContent = message;
  $('page-alert').hidden = !message;
}
async function api(path, options = {}) {
  let response;
  try {
    response = await fetch(path, { ...options, headers: { 'Content-Type': 'application/json', ...options.headers } });
  } catch {
    throw new Error('The web app is unavailable. Keep its server running, then try again.');
  }
  const data = response.status === 204 ? {} : await response.json().catch(() => ({}));
  if (!response.ok) {
    const error = new Error(data.error || 'Something went wrong. Please try again.');
    error.status = response.status;
    throw error;
  }
  return data;
}
async function startSession() {
  const result = await api('/api/sessions', { method: 'POST', body: '{}' });
  state.session = result.session_id;
}
async function checkConnection() {
  try {
    const { ready } = await api('/api/health');
    $('connection').className = `connection ${ready ? 'is-ready' : 'is-offline'}`;
    $('connection-text').textContent = ready ? 'Ready when you are' : 'Open Ollama to connect';
  } catch {
    $('connection').className = 'connection is-offline';
    $('connection-text').textContent = 'Connection unavailable';
  }
}
function updateComposer() {
  const value = $('question').value;
  $('send').disabled = state.busy || !value.trim();
  $('character-count').hidden = value.length < 600;
  $('character-count').textContent = `${value.length} / 800`;
  $('question').rows = Math.min(5, Math.max(2, value.split('\n').length + Math.floor(value.length / (innerWidth < 760 ? 38 : 100))));
}
function setBusy(busy) {
  state.busy = busy;
  $('messages').setAttribute('aria-busy', String(busy));
  for (const button of document.querySelectorAll('.starter, #new-chat, #mobile-new')) button.disabled = busy;
  updateComposer();
}
function closeNav() {
  const wasOpen = $('sidebar').classList.contains('is-open');
  $('sidebar').classList.remove('is-open');
  $('nav-scrim').hidden = true;
  $('menu-button').setAttribute('aria-expanded', 'false');
  if (wasOpen) $('menu-button').focus();
}
async function newConversation() {
  if (state.busy) return;
  closeNav();
  setBusy(true);
  try {
    if (state.starting) await state.starting.catch(() => {});
    if (state.session) await api(`/api/sessions/${encodeURIComponent(state.session)}`, { method: 'DELETE' });
    state.session = null;
    state.starting = startSession();
    await state.starting;
    $('messages').replaceChildren();
    $('messages').hidden = true;
    $('welcome').hidden = false;
    $('conversation-label').hidden = true;
    state.hasConversation = false;
    $('question').value = '';
    $('stage').scrollTop = 0;
    alertPage();
  } catch (error) { alertPage(error.message); }
  finally { setBusy(false); $('question').focus(); }
}
function showConversation(question) {
  $('welcome').hidden = true;
  $('messages').hidden = false;
  if (!state.hasConversation) {
    $('conversation-title').textContent = question;
    $('conversation-label').hidden = false;
    state.hasConversation = true;
  }
}
function assistantArticle() {
  const article = el('article', 'message assistant-message');
  article.id = `answer-${++state.messageCount}`;
  article.setAttribute('aria-label', 'Bluebook answer');
  const avatar = el('div', 'assistant-avatar'); avatar.append(icon('book'));
  const body = el('div', 'assistant-body');
  article.append(avatar, body);
  $('messages').append(article);
  return { article, body };
}
function heading(body, label) {
  const name = el('h2', 'assistant-name', 'Bluebook');
  name.append(el('span', 'answer-status', label));
  body.append(name);
}
function showLoading(body) {
  body.replaceChildren();
  heading(body, 'Looking into it');
  const text = el('p', 'loading-copy');
  text.setAttribute('role', 'status');
  const dots = el('span', 'loading-dots');
  dots.setAttribute('aria-hidden', 'true');
  for (let i = 0; i < 3; i++) dots.append(el('i'));
  text.append(dots, document.createTextNode('Working on your question…'));
  const sub = el('p', 'loading-subtext', 'The first question can take longer while the assistant starts.');
  body.append(text, sub);
  const started = Date.now();
  return setInterval(() => {
    const seconds = Math.floor((Date.now() - started) / 1000);
    sub.textContent = seconds > 35 ? `Still working — ${seconds} seconds. Some questions take a little longer.` : `Finding sources and preparing an answer · ${seconds}s`;
  }, 1000);
}
function renderAnswerText(answer, sources, sourceTargets) {
  const body = el('div', 'answer-text');
  const ids = new Set(sources.map(s => Number(s.citation)));
  for (const paragraph of answer.split(/\n\s*\n/)) {
    const p = el('p');
    for (const piece of paragraph.split(/(\[\d+(?:\s*,\s*\d+)*\]|\*\*[^*]+\*\*)/g)) {
      if (/^\[\d/.test(piece)) {
        for (const id of piece.slice(1, -1).split(',').map(Number)) {
          if (!ids.has(id)) { p.append(document.createTextNode(`[${id}]`)); continue; }
          const cite = el('button', 'citation', String(id));
          cite.type = 'button'; cite.setAttribute('aria-label', `Inspect source ${id}`);
          cite.addEventListener('click', () => {
            const card = sourceTargets.get(id);
            if (!card) return;
            card.querySelector('details').open = true;
            card.scrollIntoView({ behavior: 'smooth', block: 'center' });
            card.querySelector('summary').focus({ preventScroll: true });
            card.classList.add('is-highlighted');
            setTimeout(() => card.classList.remove('is-highlighted'), 2400);
          });
          p.append(cite);
        }
      } else if (piece.startsWith('**') && piece.endsWith('**')) {
        p.append(el('strong', '', piece.slice(2, -2)));
      } else { p.append(document.createTextNode(piece)); }
    }
    body.append(p);
  }
  return body;
}
function sourceCards(sources, targets) {
  // Merge repeated cards while retaining each original passage/citation label.
  const groups = new Map();
  for (const source of sources) {
    const key = JSON.stringify([source.url, source.title, source.accessed_at, source.cohort, source.pdf_url]);
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(source);
  }
  const section = el('section'); section.setAttribute('aria-label', 'Sources used for this answer');
  const label = el('div', 'source-label'); label.append(icon('link'), document.createTextNode(`Sources used · ${groups.size}`));
  const grid = el('div', 'sources-grid'); section.append(label, grid);
  for (const group of groups.values()) {
    const first = group[0], url = safeURL(first.url);
    const card = el('article', 'source-card');
    group.forEach(source => targets.set(Number(source.citation), card));
    const top = el('div', 'source-top');
    const domain = url ? new URL(url).hostname.replace(/^www\./, '') : 'Source';
    top.append(el('span', '', `${group.map(s => s.citation).join(', ')} · ${domain}`));
    if (url) {
      const link = el('a'); link.href = url; link.target = '_blank'; link.rel = 'noopener noreferrer';
      link.setAttribute('aria-label', `Open original source: ${first.title}`); link.append(icon('external')); top.append(link);
    }
    const details = el('details'), summary = el('summary');
    summary.append(el('strong', '', first.title), icon('chevron'));
    const content = el('div', 'source-detail');
    content.append(el('p', '', `Snapshot: ${first.accessed_at || 'Date not provided'}`));
    if (String(first.title).includes('unverified')) content.append(el('span', 'source-unverified', 'Applicability unverified'));
    if (first.cohort) content.append(el('p', '', `Applies to: ${first.cohort}`));
    if (first.scope_note) content.append(el('p', '', first.scope_note));
    const excerpts = new Map();
    for (const source of group) {
      const text = source.text || '';
      if (!excerpts.has(text)) excerpts.set(text, []);
      excerpts.get(text).push(source.citation);
    }
    for (const [text, labels] of excerpts) {
      content.append(el('p', '', `Passage ${labels.map(id => `[${id}]`).join(', ')}`), el('blockquote', '', text));
    }
    const pdf = safeURL(first.pdf_url);
    if (pdf) {
      const pages = [...new Set(group.flatMap(s => s.pdf_pages || []))].sort((a, b) => a - b);
      for (const page of pages) {
        const link = el('a', '', `PDF page ${page} ↗`); const target = new URL(pdf); target.hash = `page=${page}`;
        link.href = target.href; link.target = '_blank'; link.rel = 'noopener noreferrer'; content.append(link);
      }
    }
    details.append(summary, content); card.append(top, details); grid.append(card);
  }
  return section;
}
function renderResult(body, result) {
  body.replaceChildren();
  const label = result.status === 'answered' ? 'With sources' : result.status === 'needs_clarification' ? 'A quick clarification' : 'Limited evidence';
  heading(body, label);
  if (result.resolved_question && result.resolved_question !== result.original_question) {
    const intent = el('div', 'intent', 'Following up on: ');
    intent.append(el('span', '', result.resolved_question)); body.append(intent);
  }
  const targets = new Map();
  const sources = sourceCards(result.sources || [], targets);
  const answer = renderAnswerText(result.answer, result.sources || [], targets);
  if (result.status !== 'answered') answer.classList.add('notice-answer');
  body.append(answer);
  if (result.sources?.length) body.append(sources);
  const tools = el('div', 'message-tools');
  const copy = el('button', 'copy-button'); copy.type = 'button'; copy.append(icon('copy'), document.createTextNode('Copy answer'));
  copy.addEventListener('click', async () => {
    try {
      const references = (result.sources || []).map(s => `[${s.citation}] ${s.title}\n${s.url}`).join('\n');
      await navigator.clipboard.writeText(`${result.answer}${references ? '\n\n' + references : ''}`);
      copy.replaceChildren(icon('copy'), document.createTextNode('Copied'));
    } catch { copy.replaceChildren(icon('copy'), document.createTextNode('Copy unavailable')); }
    setTimeout(() => copy.replaceChildren(icon('copy'), document.createTextNode('Copy answer')), 2000);
  });
  tools.append(copy);
  if (Number.isFinite(result.conversation_seconds)) tools.append(el('span', '', `${result.conversation_seconds.toFixed(1)}s`));
  body.append(tools);
}
async function sendQuestion(question, existing = null) {
  if (state.busy) return;
  question = question.trim();
  if (!question || question.length > 800 || question.split(/\s+/).length > 100) {
    alertPage('Keep your question to 800 characters and 100 words.'); return;
  }
  alertPage(); closeNav(); setBusy(true); showConversation(question);
  if (!existing) {
    const user = el('article', 'message user-message'); user.setAttribute('aria-label', 'Your question');
    user.append(el('div', 'user-bubble', question)); $('messages').append(user);
    $('question').value = ''; updateComposer();
  }
  const current = existing || assistantArticle();
  const timer = showLoading(current.body);
  current.article.scrollIntoView({ behavior: 'smooth', block: 'end' });
  try {
    await state.starting;
    if (!state.session) throw new Error('Please start a new conversation to connect.');
    const result = await api('/api/chat', { method: 'POST', body: JSON.stringify({ session_id: state.session, question }) });
    clearInterval(timer); renderResult(current.body, result);
    current.article.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (error) {
    clearInterval(timer); current.body.replaceChildren(); heading(current.body, 'Let’s try that again');
    const box = el('div', 'error-answer', error.message); box.setAttribute('role', 'alert');
    const retry = el('button', 'retry-button', error.status === 410 ? 'Start a new conversation' : 'Try again');
    retry.type = 'button'; retry.addEventListener('click', () => error.status === 410 ? newConversation() : sendQuestion(question, current));
    box.append(retry); current.body.append(box); checkConnection();
  } finally {
    clearInterval(timer); setBusy(false);
    if (!$('about-dialog').open) $('question').focus({ preventScroll: true });
  }
}

$('chat-form').addEventListener('submit', event => { event.preventDefault(); sendQuestion($('question').value); });
$('question').addEventListener('input', () => { alertPage(); updateComposer(); });
$('question').addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) { event.preventDefault(); if (!state.busy) $('chat-form').requestSubmit(); }
});
for (const card of document.querySelectorAll('.starter')) card.addEventListener('click', () => sendQuestion(card.dataset.question));
for (const id of ['new-chat', 'mobile-new']) $(id).addEventListener('click', newConversation);
for (const id of ['about-nav', 'about-top']) $(id).addEventListener('click', () => { closeNav(); $('about-dialog').showModal(); });
for (const id of ['close-about', 'about-done']) $(id).addEventListener('click', () => $('about-dialog').close());
$('about-dialog').addEventListener('click', event => { if (event.target === $('about-dialog') && (event.clientX < event.target.getBoundingClientRect().left || event.clientX > event.target.getBoundingClientRect().right || event.clientY < event.target.getBoundingClientRect().top || event.clientY > event.target.getBoundingClientRect().bottom)) $('about-dialog').close(); });
$('menu-button').addEventListener('click', () => { const opened = $('sidebar').classList.toggle('is-open'); $('nav-scrim').hidden = !opened; $('menu-button').setAttribute('aria-expanded', String(opened)); if (opened) $('new-chat').focus(); });
$('nav-scrim').addEventListener('click', closeNav);
document.addEventListener('keydown', event => { if (event.key === 'Escape') closeNav(); });
window.addEventListener('pagehide', () => { if (state.session && !state.busy) fetch(`/api/sessions/${encodeURIComponent(state.session)}`, { method: 'DELETE', keepalive: true }).catch(() => {}); });
state.starting = startSession();
state.starting.catch(() => alertPage('Could not start a conversation. Check the server, then choose New conversation.'));
checkConnection();
