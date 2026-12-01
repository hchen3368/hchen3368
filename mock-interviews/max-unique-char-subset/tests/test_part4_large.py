import random

import pytest

from data.generate import MONTHS, random_words
from subset.solver import solve_large
from tests.support import assert_optimal, brute_force_score, time_limit


def test_months():
    assert_optimal(MONTHS, solve_large(MONTHS), 12)


@pytest.mark.parametrize("words, expected", [([], 0), (["sees"], 0), (["abc", "abc"], 3)])
def test_edge_cases(words, expected):
    assert_optimal(words, solve_large(words), expected)


@pytest.mark.parametrize("seed", range(30))
def test_matches_brute_force(seed):
    words = random_words(random.Random(seed).randint(1, 12), seed, max_len=6)
    assert_optimal(words, solve_large(words), brute_force_score(words))


def test_10k_words():
    words = random_words(10_000, 11)
    with time_limit(10):
        subset = solve_large(words)
    assert_optimal(words, subset, 26)
