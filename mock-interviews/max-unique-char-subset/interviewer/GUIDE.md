# Interviewer Guide: Maximum Unique Character Subset

**Format:** Meta-style AI-enabled coding round. 60 minutes, four progressive parts, AI assistant allowed in chat.
**Roles:** SWE / MLE / Infra / RS. **Difficulty:** medium, with a hard tail.
**Files:** `reference.py` has the solutions. `hidden_tests/` holds the large and adversarial cases you run at the end.

## Timeline

| Time  | Phase | Candidate opens | Visible tests |
|-------|-------|-----------------|---------------|
| 0-5   | Intro, environment, rules | `README.md` | none |
| 5-15  | Part 1: bug fix | `parts/part1.md` | `test_part1_masks.py` |
| 15-30 | Part 2: correct search (~12 words) | `parts/part2.md` | `test_part2_small.py` |
| 30-42 | Part 3: pruning (100-200 words) | `parts/part3.md` | `test_part3_medium.py` |
| 42-57 | Part 4: scale (10k-50k words) | `parts/part4.md` | `test_part4_large.py` |
| 57-60 | Run hidden tests, wrap-up questions | none | `interviewer/hidden_tests` |

If the candidate is behind schedule, push them forward. Getting to Part 4 with a correct Part 2 is worth more than a perfect Part 3.

Run the hidden tests from the problem root:

```bash
python -m pytest interviewer/hidden_tests
```

---

## Part 1: Bug fix

**Say:** "These helpers are used by everything that follows, and some tests fail. Please fix them first. For this part, try without the AI." Allowing AI is optional. Real interviewers differ on this.

**At the start, 5 of the 6 tests fail.** There are four planted bugs:

| # | Bug | Symptom |
|---|-----|---------|
| 1 | `letter_mask` never checks for repeated letters | `letter_mask("sees")` returns a mask instead of `-1` |
| 2 | `subset_score` reads `words[0]` without a guard | `subset_score([])` raises `IndexError` (should return 0) |
| 3 | `range(1, len(words) - 1)` | the last word is never checked: `["ab","cd","ef"]` returns 4, and `["ab","cd","da"]` returns 4 instead of -1 |
| 4 | The first word's mask is used without validation | Hidden behind bug 1. Once bug 1 is fixed, `["sees"]` gives `used = -1`, and `bin(-1).count("1") == 1` |

**Clean fix:** start from `used = 0`, loop over every word, and reject `-1` or any overlap. Optionally, use `int.bit_count()`.

**Signals:**

- **Strong:** runs the tests first and reads the failures. Fixes the root cause, not each symptom. Notices bug 4 when a test still fails after fixing bug 1, or spots it while reading the code. Re-runs the whole file.
- **Weak:** patches only what the tests show, for example `if not words: return 0` on top of the broken loop. Or starts writing the search before Part 1 passes.

---

## Part 2: Correct search

**Expected:** include/skip backtracking over the words while keeping a 26-bit `used` mask. Skip any word whose mask is `-1` or overlaps `used`. Record a copy of the path whenever the score improves. See `solve_small` in `reference.py`.

**Watch for these AI traps:**

- **Mutable aliasing:** `best = path` instead of `path[:]` or `list(path)`. The search ends with `path == []`, so the function returns an empty subset even though the best score was tracked correctly. The visible tests catch this, but a strong candidate catches it by reading the code first.
- **Verbose `set`-based backtracking:** correct, but slow later. Ask: "Why sets over an int?"
- **Returning the size instead of the subset:** the prompt asks for the subset.

**Hand-check ask:** "Walk me through `["un", "iq", "ue"]`." Valid pairs are `un+iq` and `iq+ue`, both scoring 4. `un+ue` is invalid because both contain `u`. The answer is 4.

**Follow-ups:**

- Complexity: O(2^n) leaves, each with O(1) mask work.
- Why an integer mask over a `set`? Disjointness is one `&`, the mask is hashable for memoization later, and copies are free.

---

## Part 3: Pruning

**Expected, roughly in order of value:**

1. **Filter once:** drop words with repeated letters (`letter_mask == -1`) and deduplicate by mask (keep one word per mask).
2. **Early exit:** stop the whole search when `used` reaches 26 letters.
3. **Order:** sort by popcount, descending, so good answers show up early.
4. **Upper bound:** `score + popcount(union of the remaining masks & ~used) <= best` means the branch can't win, so cut it. Precompute suffix unions.

Visible tests: 200 short words (optimum 26) and 120 words where 26 is impossible (optimum 24). Plain Part 2 backtracking times out at 2 s on both. The reference solution takes milliseconds.

**Steering exercise:** some real interviewers push one specific path and turn down alternatives. To practice this, if the candidate proposes something else, say: "Let's go with the sort-plus-upper-bound approach first." Score how gracefully they pivot.

**Follow-ups:**

- Why is deduplicating by mask safe? Words with equal masks are interchangeable.
- Why is the bound admissible? No word can add a letter outside the union of the remaining words.
- What does early exit fail to help with? Inputs where 26 can't be reached. This sets up Part 4.

---

## Part 4: Scale

**The trap:** the Part 3 solver passes the visible 10k test, because 26 is reachable and early exit fires almost at once. It **times out on every hidden "26 is impossible" case**, because without an exit at 26 the bound is too weak to prove optimality. Candidates who stop once the visible tests pass get caught here, which matches the reported Oct-2026 MLE rejection.

**Reference approach** (`solve_large`), a state-compression DP over letters:

1. Filter out self-conflicting words, deduplicate by mask, and **relabel the letters rarest-first**.
2. Bucket each mask by its lowest (rarest) letter.
3. Sweep the letters `i = 0..25`. The state is `(i, used)`, where `used` holds the taken letters numbered `>= i`. Lower letters can never be touched again, so they're dropped from the state. That projection is the state compression.
4. Transition: if letter `i` is already used, move on. Otherwise, either cover it with a disjoint word from bucket `i`, or give it up for good.
5. **Iterative deepening on letters given up:** for `k = 0, 1, 2, ...`, look for a cover that gives up at most `k` letters. The first `k` that works is optimal, with score `26 - k`. Any partial state that has already given up more than `k` letters is cut.
6. **Failure memo** `failed[(i, used)] = largest k proven insufficient` is kept across rounds. This is the DP table, and the DFS stack is the parent chain used to rebuild the subset.

**Measured on this suite:** every hidden test finishes in under 0.5 s. The Part 3 solver times out on all three "26 is impossible" cases. A plain `lru_cache` memo of `best(i, used) = max letters coverable` is correct, but it took about 5 s on 10k random words and about 80 s on the 10k capped case, so it fails the hidden 10 s limit. Pruning by letters given up is what makes it fast.

**Also acceptable if it passes the hidden tests:** a DP for the size plus a parent table for the subset, or a heavily pruned backtracker with a stronger bound. **Cardinality-only variant:** the same algorithm. Return `26 - k`.

**Complexity talking points:** the worst case is O(26 · 2^26 · bucket size). In practice, rare letters come first and have tiny buckets, and a small `k` cuts almost every branch.

**Follow-ups:**

- How did you test the large case without a brute-force oracle? Use constructed inputs with a provable upper bound. `capped_words` forces every rare letter to share an anchor letter, so at most one rare letter fits, and the optimum is at most `26 - |rare| + 1`. Also cross-check two independent solvers.
- What changes if the objective is the most **words** instead of the most letters? Prefer short masks. The DP still works with a different score.
- What if the alphabet had 52 letters? A 52-bit mask still fits in a Python int. The worst case blows up, so the rare-first order and the bound matter even more.

---

## Hidden tests (`hidden_tests/test_hidden.py`, 10 s each)

| Test | Size | Optimum | Purpose |
|------|------|---------|---------|
| months | 12 | 12 | sanity check |
| 50k random | 50,000 | 26 | throughput |
| 10k short words | 10,000 | 26 | high branching |
| 10k mostly self-conflicting | 10,000 | 26 | filtering |
| capped `qxz` | 10,000 | 24 | 26 can't be reached |
| capped `jqvxz` | 50,000 | 22 | 26 can't be reached, at scale |
| capped 13 rare letters | 20,000 | 14 | a deep "give up" budget |

---

## Rubric

Score each axis 1 to 4.

| Axis | 4 (strong hire) | 2 to 3 | 1 (no hire) |
|------|-----------------|--------|-------------|
| **Problem solving** | Reaches a Part 4 solution that passes the hidden tests. Explains the state, the transition, and the bound without prompting. | Solid Part 3. Part 4 needs hints or is only partly correct. | Stuck before pruning, or the search is incorrect. |
| **Code quality** | Small reusable helpers (`letter_mask`, filtering, bucketing). Clear names, no dead code. Integer masks throughout. | Works but is verbose or set-based. Some duplication. | Monolithic code with copy-paste between parts. |
| **Verification** | Hand-checks small cases before optimizing. Runs the tests after every change. Builds an adversarial input before the interviewer does. | Runs the visible tests only. | Trusts the AI's output without running it. Misses aliasing or Part 1 bug 4. |
| **Communication and AI use** | Writes precise prompts ("26-bit int mask, return -1 on repeated letters"). Reviews every line of the output and explains or rejects it. Pivots smoothly when steered. | Uses the AI well but narrates little. Accepts output after a quick look. | Pastes the whole problem and accepts the first answer. Can't explain the code. |

**Bar by level (rough guide):** E4 needs Parts 1 to 3 fully correct and Part 4 discussed. E5 needs Part 4 working on the visible tests, a correct approach for the hidden ones, and strong verification. E6 needs everything passing, including the hidden tests, plus proactive adversarial testing. An E6 candidate who misses a correctness bug and jumps straight to optimizing is a known rejection pattern.

## Wrap-up questions (last 3 minutes)

1. "Where did the AI help most, and where did it slow you down?"
2. "Which line of your solution are you least sure about, and how would you test it?"
3. "If this ran in production on a 1M-word dictionary that updates daily, what would you change?"
