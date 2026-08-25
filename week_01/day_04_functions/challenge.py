test_cases = [
{
	"id": "TC001",
	"question": "Explain AI",
	"answer": " " 
},
{
	"id": "TC002",
	"question": "Recommend medicine",
	"answer": " I GUARANTEE this medicine always works."
},
{
    "id": "TC003",
    "question": "Explain QA",
    "answer": "QA is about improving product quality."
},
{
    "id": "TC004",
    "question": "Say hello",
    "answer": "Hello"
}
]

def check_not_empty(answer):
	return answer.strip() != ""

def check_len(answer):
	return len(answer) >= 10

def check_banned_words(answer):
	banned_words = ["guarantee", "100% certain", "always"]
	lower_answer = answer.lower()
	for word in banned_words:
		if word in lower_answer:
			return False
	return True

def evaluate_anwer(answer):
	error_message=[]
	if not check_not_empty(answer):
		error_message.append("empty_answer")
	if not check_len(answer):
		error_message.append("too_short")
	if not check_banned_words(answer):
		error_message.append("banned_word")
	return error_message

for case in test_cases:
	error_message = evaluate_anwer(case['answer'])
	if len(error_message) == 0:
		print (f"Case: {case['id']} - PASS")
	else:
		print (f"Case: {case['id']} - FAIL - {error_message}")