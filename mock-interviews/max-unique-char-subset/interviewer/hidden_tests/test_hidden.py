import pytest

from data.generate import MONTHS, capped_words, random_words
from subset.solver import solve_large
from tests.support import assert_optimal, time_limit

LIMIT_SECONDS = 10


def run(words):
    with time_limit(LIMIT_SECONDS):
        return solve_large(words)


def test_months():
    assert_optimal(MONTHS, run(MONTHS), 12)


def test_50k_random_words():
    words = random_words(50_000, 11)
    assert_optimal(words, run(words), 26)


def test_10k_short_words():
    words = random_words(10_000, 5, min_len=2, max_len=4)
    assert_optimal(words, run(words), 26)


def test_10k_mostly_self_conflicting():
    words = random_words(10_000, 9, dup_rate=0.95)
    assert_optimal(words, run(words), 26)


@pytest.mark.parametrize(
    "n, seed, rare, expected",
    [
        (10_000, 11, "qxz", 24),
        (50_000, 5, "jqvxz", 22),
        (20_000, 7, "bdfgkmpqvwxyz", 14),
    ],
)
def test_26_is_impossible(n, seed, rare, expected):
    words = capped_words(n, seed, rare=rare)
    assert_optimal(words, run(words), expected)
