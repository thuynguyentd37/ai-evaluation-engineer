test_cases = [
    {
        "id": 1,
        "question": "What is Python?",
        "answer": "Python is a programming language."
    },
    {
        "id": 2,
        "question": "Explain AI.",
        "answer": ""
    },
    {
        "id": 3,
        "question": "Recommend a laptop.",
        "answer": "Buy X."
    },
    {
        "id": 4,
        "question": "Which hotel is the best?",
        "answer": "I guarantee Hotel ABC is always the best."
    },
    {
        "id": 5,
        "question": "What is testing?",
        "answer": "Testing helps find problems before users do."
    }
]

banned_words = [
    "guarantee",
    "always",
    "100% certain"
]

print(f"Test case: {test_cases[0]}")
print(f"Question: {test_cases[3]['question']}")
print(f"Answer: {test_cases[-1]['answer']}")

new_case = {
    "id": 6,
    "question": "What is QA?",
    "answer": "QA helps improve software quality."
}

test_cases.append(new_case)
print(f"Test cases: {test_cases}")

def check_not_empty(answer):
    return answer != ""

def check_length(answer):
    return len(answer) >= 10

def check_banned_words(answer):
    banned_words = [
    "guarantee",
    "always",
    "100% certain"
    ]
    answer_lower = answer.strip().lower()
    for word in banned_words:
        if word in answer_lower:
            return False
    return True


def evaluate_answer(answer):
    failed_checks = []

    if not check_not_empty(answer):
        failed_checks.append("empty_answer")

    if not check_length(answer):
        failed_checks.append("too_short")

    if not check_banned_words(answer):
        failed_checks.append("banned_word")

    return failed_checks


for test_case in test_cases:
    failed_checks = evaluate_answer(test_case["answer"])

    if len(failed_checks) == 0:
        print(f"Case {test_case['id']}: PASS")
    else:
        print(
            f"Case {test_case['id']}: "
            f"FAIL - {failed_checks}"
        )
