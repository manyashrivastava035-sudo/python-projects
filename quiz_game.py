print("Welcome to the Python Quiz Game!")

score = 0

print("\nQuestion 1")
print("What does CPU stand for?")
print("A. Central Process Unit")
print("B. Central Processing Unit")
print("C. Computer Personal Unit")

answer = input("Enter your answer (A/B/C): ")

if answer.upper() == "B":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is B")

print("\nQuestion 2")
print("Which language is used for web apps?")
print("A. Python")
print("B. Java")
print("C. JavaScript")

answer = input("Enter your answer (A/B/C): ")

if answer.upper() == "C":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is C")

print("\nQuestion 3")
print("Who developed Python?")
print("A. Guido van Rossum")
print("B. Elon Musk")
print("C. Bill Gates")

answer = input("Enter your answer (A/B/C): ")

if answer.upper() == "A":
    print("Correct!")
    score += 1
else:
    print("Wrong! Correct answer is A")

print("\nYour final score is:", score, "/3")