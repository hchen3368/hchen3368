# Part 1: Bug fix (target: about 10 minutes)

## The problem (applies to all parts)

You're given a list of lowercase words, for example `["jan", "feb", "mar", "apr", ...]`. Pick a **subset of the words** so that:

- no letter appears twice anywhere in the subset, whether inside one word or across two words, and
- the number of distinct letters covered is as large as possible.

Return the **subset of words**, not just its size. If several subsets tie, any one of them is accepted.

## Your task

`subset/masks.py` has two helpers that the rest of the solution will build on:

- `letter_mask(word)` returns a 26-bit integer where bit `i` is set if letter `chr(ord('a') + i)` is in the word, or `-1` if any letter appears more than once.
- `subset_score(words)` returns how many distinct letters a candidate subset covers, or `-1` if the subset is invalid.

The helpers have bugs. Several tests in `tests/test_part1_masks.py` fail.

```bash
python -m pytest tests/test_part1_masks.py
```

Find and fix the bugs before you write any search code.

The interviewer may ask you to do this part **without the AI**. Try it that way first.
