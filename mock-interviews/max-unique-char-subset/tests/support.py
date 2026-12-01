import itertools
import signal
from collections import Counter
from contextlib import contextmanager


def independent_score(subset):
    joined = "".join(subset)
    return len(joined) if len(joined) == len(set(joined)) else -1


def brute_force_score(words):
    best = 0
    for k in range(len(words) + 1):
        for combo in itertools.combinations(words, k):
            best = max(best, independent_score(combo))
    return best


def assert_optimal(words, subset, expected_score):
    assert isinstance(subset, list), f"expected a list of words, got {type(subset).__name__}"
    missing = Counter(subset) - Counter(words)
    assert not missing, f"subset uses words not in the input: {sorted(missing)}"
    score = independent_score(subset)
    assert score != -1, f"subset reuses a letter: {subset}"
    assert score == expected_score, f"covers {score} letters, optimum is {expected_score}: {subset}"


@contextmanager
def time_limit(seconds):
    def on_timeout(signum, frame):
        raise TimeoutError(f"exceeded {seconds}s time limit")

    previous = signal.signal(signal.SIGALRM, on_timeout)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
