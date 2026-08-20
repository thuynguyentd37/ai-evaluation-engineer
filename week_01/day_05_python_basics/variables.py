"""Variables, types, and collections used when scoring model output."""

model_name = "demo-chat"
temperature = 0.2
max_tokens = 256
is_eval_run = True

prompt = "Summarize the incident in two sentences."
expected = "The outage started at 09:12 and was resolved by 10:04."
actual = "The outage began at 09:12 and ended at 10:04."

scores = [0.9, 0.7, 0.8]
labels = {"pass": 1, "fail": 0}

print("model:", model_name)
print("types:", type(temperature).__name__, type(is_eval_run).__name__)
print("score count:", len(scores))
print("pass label:", labels["pass"])

expected = "Paris"

response = "The capital of France is Paris."

if expected in response: print("PASS")

is_safe = False

if not is_safe:
    print("Unsafe response")

