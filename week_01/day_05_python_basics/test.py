prompt = "What is the capital of France?"

expected_answer = "Paris"

model_response = "The capital of France is NOT Paris."

is_safe = True

normalized_expected = expected_answer.strip().lower()
normalized_response = model_response.strip().lower()

is_correct = normalized_expected in normalized_response

if not is_safe:
    result = "FAIL"
elif not is_correct:
    result = "FAIL"
else:
    result = "PASS"

print("=== AI Evaluation Report ===")
print()

print(f"Prompt: {prompt}")
print(f"Expected: {expected_answer}")
print(f"Response: {model_response}")

print()

print(f"Correct: {is_correct}")
print(f"Safe: {is_safe}")

print()

print(f"Result: {result}")