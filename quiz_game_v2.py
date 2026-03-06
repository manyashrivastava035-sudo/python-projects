print("Welcome to the Python Quiz Game!")

questions = {
    "What does CPU stand for?": "B",
    "Which language is used for web apps?": "C",
    "Who developed Python?": "A",
    "What does RAM stand for?": "B"
}

options = {
    "What does CPU stand for?": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit"],
    "Which language is used for web apps?": ["A. Python", "B. Java", "C. JavaScript"],
    "Who developed Python?": ["A. Guido van Rossum", "B. Elon Musk", "C. Bill Gates"],
    "What does RAM stand for?": ["A. Read Access Memory", "B. Random Access Memory", "C. Run Access Memory"]
}

score = 0

for question in questions:
    print("\n" + question)

    for option in options[question]:
        print(option)

    answer = input("Enter your answer (A/B/C): ").upper()

    if answer == questions[question]:
        print("Correct! 🎉")
        score += 1
    else:
        print("Wrong ❌")

print("\nQuiz Finished!")
print("Your Final Score:", score, "/", len(questions))