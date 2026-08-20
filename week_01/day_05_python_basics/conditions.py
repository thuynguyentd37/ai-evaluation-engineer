"""Pass / fail decisions from simple scoring rules."""

latency_ms = 420
contains_answer = True
word_count = 8

if latency_ms > 2000:
    verdict = "fail"
    reason = "too slow"
elif not contains_answer:
    verdict = "fail"
    reason = "missing expected answer"
elif word_count < 3:
    verdict = "fail"
    reason = "too short"
else:
    verdict = "pass"
    reason = "meets latency, content, and length checks"

print("verdict:", verdict)
print("reason:", reason)
