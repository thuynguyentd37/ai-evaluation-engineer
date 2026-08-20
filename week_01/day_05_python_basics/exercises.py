"""Practice: fill these in, then run this file."""


def normalize_output(text: str) -> str:
    """Return text stripped of extra spaces and lowercased."""
    # TODO
    return text


def contains_keyword(text: str, keyword: str) -> bool:
    """Return True if keyword appears in text (case-insensitive)."""
    # TODO
    return False


def score_length(text: str, min_words: int = 3, max_words: int = 40) -> str:
    """Return 'pass' if word count is in range, otherwise 'fail'."""
    # TODO
    return "fail"


if __name__ == "__main__":
    sample = "  The capital of France is Paris.  "
    print("normalize:", normalize_output(sample))
    print("keyword:", contains_keyword(sample, "paris"))
    print("length:", score_length(sample))
