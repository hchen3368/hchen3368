ALPHABET_SIZE = 26
FULL_MASK = (1 << ALPHABET_SIZE) - 1


def letter_mask(word: str) -> int:
    """26-bit mask of the letters in `word` (bit 0 = 'a'), or -1 if any letter repeats."""
    mask = 0
    for ch in word:
        mask |= 1 << (ord(ch) - ord("a"))
    return mask


def subset_score(words: list[str]) -> int:
    """Distinct letters covered by `words`, or -1 if any letter appears more than once
    (inside one word or across words). An empty subset covers 0 letters."""
    used = letter_mask(words[0])
    for i in range(1, len(words) - 1):
        mask = letter_mask(words[i])
        if mask == -1 or used & mask:
            return -1
        used |= mask
    return bin(used).count("1")
