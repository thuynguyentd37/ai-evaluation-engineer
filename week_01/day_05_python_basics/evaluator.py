"""Tiny rule-based evaluator: normalize output, check content, return a verdict."""


def normalize(text: str) -> str:
    return text.strip().lower()


def evaluate(actual: str, expected_keyword: str, max_words: int = 40) -> dict:
    cleaned = normalize(actual)
    word_count = len(cleaned.split())
    contains_keyword = expected_keyword.lower() in cleaned

    if not cleaned:
        verdict = "fail"
        reason = "empty response"
    elif not contains_keyword:
        verdict = "fail"
        reason = f"missing keyword: {expected_keyword}"
    elif word_count > max_words:
        verdict = "fail"
        reason = "too long"
    else:
        verdict = "pass"
        reason = "keyword present and length ok"

    return {
        "verdict": verdict,
        "reason": reason,
        "word_count": word_count,
        "contains_keyword": contains_keyword,
    }


if __name__ == "__main__":
    result = evaluate(
        actual="  The capital of France is Paris.  ",
        expected_keyword="paris",
    )
    print(result)
