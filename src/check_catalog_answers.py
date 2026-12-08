"""Record a few development examples; this is not a held-out evaluation."""

# AI-generated with OpenAI Codex; see ATTRIBUTION.md, program guide discovery step.
import json
from pathlib import Path

try:
    from .answer import answer_question
except ImportError:
    from answer import answer_question

QUESTIONS = [
    "What are the course requirements for Duke's Creative Writing minor?",
    "According to the 2026-27 bulletin, how many course credits does a Trinity undergraduate need to graduate?",
    "I matriculated in Fall 2026. Which ECE undergraduate handbook should I use?",
    "Where can I get help practicing a class presentation?",
    "Do I need an appointment to use the Math Help Rooms?",
    "What is my current GPA?",
]


def main():
    config = json.loads(Path('models/gemma3.json').read_text(encoding='utf-8'))
    results = []
    for question in QUESTIONS:
        print(question, flush=True)
        try:
            result = answer_question(question, config)
        except Exception as exc:
            result = {'question': question, 'status': 'error', 'error': str(exc)}
        results.append(result)
        Path('results/catalog_answer_checks.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(result.get('answer', result.get('error')), flush=True)
        print('Status:', result['status'], flush=True)


if __name__ == '__main__':
    main()
