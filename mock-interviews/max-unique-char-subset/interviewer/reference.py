"""Reference solutions. Interviewer-only: do not open while practicing as the candidate."""

ALPHABET_SIZE = 26
A = ord("a")


def letter_mask(word: str) -> int:
    mask = 0
    for ch in word:
        bit = 1 << (ord(ch) - A)
        if mask & bit:
            return -1
        mask |= bit
    return mask


def solve_small(words: list[str]) -> list[str]:
    masks = [letter_mask(w) for w in words]
    best_score, best_subset = 0, []
    path = []

    def backtrack(i, used):
        nonlocal best_score, best_subset
        if i == len(words):
            score = used.bit_count()
            if score > best_score:
                best_score, best_subset = score, path[:]
            return
        m = masks[i]
        if m != -1 and not (m & used):
            path.append(words[i])
            backtrack(i + 1, used | m)
            path.pop()
        backtrack(i + 1, used)

    backtrack(0, 0)
    return best_subset



def _unique_masks(words):
    by_mask = {}
    for w in words:
        m = letter_mask(w)
        if m > 0 and m not in by_mask:
            by_mask[m] = w
    return by_mask


def solve_medium(words: list[str]) -> list[str]:
    by_mask = _unique_masks(words)
    masks = sorted(by_mask, key=lambda m: -m.bit_count())
    n = len(masks)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] | masks[i]
    best_score, best_path = 0, []
    path = []

    def dfs(i, used):
        nonlocal best_score, best_path
        score = used.bit_count()
        if score > best_score:
            best_score, best_path = score, path[:]
        if best_score == ALPHABET_SIZE:
            return
        for j in range(i, n):
            if score + (suffix[j] & ~used).bit_count() <= best_score:
                return
            m = masks[j]
            if not (m & used):
                path.append(m)
                dfs(j + 1, used | m)
                path.pop()
                if best_score == ALPHABET_SIZE:
                    return

    dfs(0, 0)
    return [by_mask[m] for m in best_path]


def _relabel_rare_first(masks):
    freq = [0] * ALPHABET_SIZE
    for m in masks:
        for b in range(ALPHABET_SIZE):
            if m >> b & 1:
                freq[b] += 1
    rank = [0] * ALPHABET_SIZE
    for r, b in enumerate(sorted(range(ALPHABET_SIZE), key=lambda b: freq[b])):
        rank[b] = r

    def relabel(m):
        out = 0
        for b in range(ALPHABET_SIZE):
            if m >> b & 1:
                out |= 1 << rank[b]
        return out

    return relabel


def _cover_with_budget(groups, budget, failed):
    """DFS over letters, rarest first. Letter i is already taken, covered by a word whose
    lowest letter is i, or given up (costs 1 budget). `failed[(i, used)]` remembers the
    largest budget already proven insufficient for that state, shared across calls."""
    chosen = []

    def dfs(i, used, budget):
        if i == ALPHABET_SIZE:
            return True
        bit = 1 << i
        if used & bit:
            return dfs(i + 1, used & ~bit, budget)
        key = (i, used)
        if failed.get(key, -1) >= budget:
            return False
        for w in groups[i]:
            if not (w & used):
                chosen.append(w)
                if dfs(i + 1, (used | w) & ~bit, budget):
                    return True
                chosen.pop()
        if budget and dfs(i + 1, used, budget - 1):
            return True
        failed[key] = budget
        return False

    return chosen if dfs(0, 0, budget) else None


def solve_large(words: list[str]) -> list[str]:
    by_mask = _unique_masks(words)
    if not by_mask:
        return []
    relabel = _relabel_rare_first(by_mask)
    groups = [[] for _ in range(ALPHABET_SIZE)]
    original = {}
    for m in sorted(by_mask, key=lambda m: -m.bit_count()):
        r = relabel(m)
        original[r] = m
        groups[(r & -r).bit_length() - 1].append(r)
    failed = {}
    for budget in range(ALPHABET_SIZE + 1):
        chosen = _cover_with_budget(groups, budget, failed)
        if chosen is not None:
            return [by_mask[original[r]] for r in chosen]
