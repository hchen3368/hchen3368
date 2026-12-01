# Mock AI-Enabled Coding Interview: Maximum Unique Character Subset

A 60-minute practice round in the style of Meta's AI-enabled coding interview: one problem in a small multi-file codebase, in four parts (bug fix, then implement, then optimize, then scale), with an AI assistant available in chat.

> **Candidate:** read this file and `parts/part1.md` only. Open each later part when you finish the one before it. Don't open `interviewer/`: it holds the solutions and the hidden tests.

## What the real round looks like (as reported, late 2025 to 2026)

- **60 minutes, CoderPad, AI assistant in a sidebar.** It replaces one of the onsite coding rounds. You can switch models. The assistant answers in chat. It can't edit your files, so you paste code in and copy its answers out.
- **One problem in a small codebase, in stages:** fix a bug, implement, optimize, scale. Part of the code and tests are written for you, and you run the tests yourself.
- **Some interviewers ban AI for the bug-fix stage.** Be ready to debug by hand.
- **Scored on four axes:** problem solving, code quality, verification, and communication. You have to explain and defend every line you submit, including lines the AI wrote.
- **The interviewer runs hidden tests,** usually larger or adversarial inputs. Candidates report losing the round on a hidden large case even after the visible tests passed.

## How to run this mock

**Setup** (Python 3.10 or later):

```bash
pip install pytest
```

```bash
cd mock-interviews/max-unique-char-subset
```

```bash
python -m pytest
```

All tests fail at the start. That's expected. To run one part's tests:

```bash
python -m pytest tests/test_part1_masks.py
```

**Choose a mode:**

1. **Solo.** Set a 60-minute timer. Use a separate chat window (any model) as your "AI assistant", and paste code into it rather than letting it edit files. Talk out loud as if an interviewer were listening. Afterwards, run the hidden tests and score yourself with the rubric in `interviewer/GUIDE.md`.
2. **Claude as interviewer.** Start a new Claude session and say: *"Act as the interviewer using `mock-interviews/max-unique-char-subset/interviewer/GUIDE.md`. Don't show me the guide or the solutions. Reveal one part at a time, ask the follow-up questions, run the hidden tests at the end, and score me against the rubric."* Use a different chat as your AI assistant.

## Rules of the round

- Edit only files under `subset/`. Don't change the tests.
- Use the AI assistant whenever you like. You own every line it gives you, and you're expected to explain each one.
- Run the tests yourself, and run them often.
- Say what you're doing: what you asked the AI, why you're accepting or rejecting its answer, and how you know your code is correct.

## Layout

```
subset/masks.py      bitmask helpers (Part 1 bug fix)
subset/solver.py     solve_small / solve_medium / solve_large (Parts 2-4)
data/generate.py     deterministic test-data generators
tests/               visible tests, one file per part
parts/               the prompt for each part; open them in order
interviewer/         interviewer guide, reference solutions, hidden tests (candidate: don't open)
```
