# Part 2: Correct search for small inputs (target: about 15 minutes)

Implement `solve_small(words)` in `subset/solver.py`. The input has around 12 words. Correctness matters most here. Speed doesn't matter yet.

```bash
python -m pytest tests/test_part2_small.py
```

What the interviewer is watching for:

- **Representation:** how you track which letters are used, and why you chose it.
- **Edge cases:** an empty input, words with repeated letters, duplicate words, one word covering all 26 letters.
- **Verification before moving on:** work through `["un", "iq", "ue"]` by hand. Which subsets are valid, and what's the best score?
- **If the AI wrote it:** read every line. Could the subset you return differ from the one that produced the best score?
