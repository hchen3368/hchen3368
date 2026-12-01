import random
import string

MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def random_words(n, seed, min_len=2, max_len=8, dup_rate=0.3):
    rng = random.Random(seed)
    words = []
    for _ in range(n):
        length = rng.randint(min_len, max_len)
        if rng.random() < dup_rate:
            word = "".join(rng.choice(string.ascii_lowercase) for _ in range(length))
        else:
            word = "".join(rng.sample(string.ascii_lowercase, length))
        words.append(word)
    return words


def capped_words(n, seed, rare="qxz", anchor="e", min_len=2, max_len=8):
    """Every word containing a `rare` letter also contains `anchor`, so at most one rare
    letter can be covered: the optimum is at most 26 - len(rare) + 1."""
    rng = random.Random(seed)
    pool = [c for c in string.ascii_lowercase if c not in rare and c != anchor]
    words = []
    for _ in range(n):
        length = rng.randint(min_len, max_len)
        if rng.random() < 0.1:
            letters = [rng.choice(rare), anchor] + rng.sample(pool, length - 2)
        else:
            letters = rng.sample(pool + [anchor], length)
        rng.shuffle(letters)
        words.append("".join(letters))
    return words
