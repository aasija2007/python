# Simple Quiz App (MCQ)

questions = [
    {
        "question": "What is the output of print(2 ** 3)?",
        "options": ["A. 6", "B. 8", "C. 9", "D. 5"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. function", "C. def", "D. define"],
        "answer": "C"
    },
    {
        "question": "Which data type is immutable?",
        "options": ["A. List", "B. Dictionary", "C. Set", "D. Tuple"],
        "answer": "D"
    },
    {
        "question": "What does len() do?",
        "options": ["A. Finds type", "B. Finds length", "C. Adds values", "D. Deletes data"],
        "answer": "B"
    }
]

score = 0

print("🎯 Welcome to the Python Quiz App!\n")

for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer is {q['answer']}\n")

print("🏁 Quiz Finished!")
print(f"Your Score: {score}/{len(questions)}")