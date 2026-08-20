"""String operations that show up in simple LLM evaluations."""

response = "  The capital of France is Paris.  "
normalized = response.strip().lower()

starts_ok = normalized.startswith("the capital")
contains_answer = "paris" in normalized
word_count = len(normalized.split())

print("normalized:", normalized)
print("starts_ok:", starts_ok)
print("contains_answer:", contains_answer)
print("word_count:", word_count)
print("preview:", f"{normalized[:20]}...")
