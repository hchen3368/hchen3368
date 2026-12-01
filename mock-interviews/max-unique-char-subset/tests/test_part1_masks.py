from subset.masks import letter_mask, subset_score


def test_letter_mask_basic():
    assert letter_mask("abc") == 0b111
    assert letter_mask("z") == 1 << 25
    assert letter_mask("") == 0


def test_letter_mask_rejects_repeated_letters():
    assert letter_mask("sees") == -1
    assert letter_mask("aa") == -1


def test_subset_score_disjoint_words():
    assert subset_score(["jan", "feb"]) == 6
    assert subset_score(["ab", "cd", "ef"]) == 6


def test_subset_score_overlap_is_invalid():
    assert subset_score(["jan", "mar"]) == -1
    assert subset_score(["ab", "cd", "da"]) == -1


def test_subset_score_empty_subset():
    assert subset_score([]) == 0


def test_subset_score_word_with_repeated_letters_is_invalid():
    assert subset_score(["sees"]) == -1
    assert subset_score(["ab", "sees"]) == -1
