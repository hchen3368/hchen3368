import random

import pytest

from data.generate import MONTHS, capped_words, random_words
from subset.solver import solve_medium
from tests.support import assert_optimal, brute_force_score, time_limit


def test_months():
    assert_optimal(MONTHS, solve_medium(MONTHS), 12)


@pytest.mark.parametrize("words, expected", [([], 0), (["sees"], 0), (["abc", "abc"], 3)])
def test_edge_cases(words, expected):
    assert_optimal(words, solve_medium(words), expected)


@pytest.mark.parametrize("seed", range(30))
def test_matches_brute_force(seed):
    words = random_words(random.Random(seed).randint(1, 12), seed, max_len=6)
    assert_optimal(words, solve_medium(words), brute_force_score(words))


def test_200_short_words():
    words = random_words(200, 3, min_len=2, max_len=4)
    with time_limit(2):
        subset = solve_medium(words)
    assert_optimal(words, subset, 26)


def test_120_words_where_26_is_impossible():
    words = capped_words(120, 4, max_len=5)
    with time_limit(2):
        subset = solve_medium(words)
    assert_optimal(words, subset, 24)
