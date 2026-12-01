# Part 4: Tens of thousands of words (target: about 15 minutes)

Implement `solve_large(words)`. The input has 10,000 to 50,000 words, and each test has a **10-second** limit. It still has to return the optimal subset.

```bash
python -m pytest tests/test_part4_large.py
```

**The visible tests are not the whole suite.** When you finish, the interviewer runs a hidden set of large inputs. Some of those inputs can't reach all 26 letters.

Before you code, explain:

- what the state is, and what the transition is,
- how you'll rebuild the chosen subset, not just its size,
- the worst-case complexity, and why the real inputs run much faster than that.
