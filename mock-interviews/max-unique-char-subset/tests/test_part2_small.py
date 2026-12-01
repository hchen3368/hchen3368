import random
import string

import pytest

from data.generate import MONTHS, random_words
from subset.solver import solve_small
from tests.support import assert_optimal, brute_force_score


def test_months():
    assert_optimal(MONTHS, solve_small(MONTHS), 12)


@pytest.mark.parametrize(
    "words, expected",
    [
        ([], 0),
        (["sees", "noon"], 0),
        (["abc"], 3),
        (["abc", "abc"], 3),
        (["ab", "cd", "abcd"], 4),
        (["un", "iq", "ue"], 4),
        (["cha", "r", "act", "ers"], 6),
        (["abcdefghijklmnopqrstuvwxyz"], 26),
        (["aa", "bb", "ab"], 2),
    ],
)
def test_hand_checked(words, expected):
    assert_optimal(words, solve_small(words), expected)


@pytest.mark.parametrize("seed", range(40))
def test_matches_brute_force(seed):
    words = random_words(random.Random(seed).randint(1, 12), seed, max_len=6)
    assert_optimal(words, solve_small(words), brute_force_score(words))


@pytest.mark.parametrize("seed", range(20))
def test_small_alphabet(seed):
    rng = random.Random(seed)
    alphabet = string.ascii_lowercase[: rng.randint(3, 8)]
    words = ["".join(rng.choice(alphabet) for _ in range(rng.randint(1, 4))) for _ in range(10)]
    assert_optimal(words, solve_small(words), brute_force_score(words))
