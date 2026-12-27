
# Cognifyz IT Solutions
# Internship Task 1: Text-Based Quiz Game
# Language: Python

def display_welcome():
    print("\n" + "=" * 45)
    print("          WELCOME TO QUIZ GAME")
    print("=" * 45)
    print("Instructions:")
    print("1. Answer all 10 questions.")
    print("2. Choose A, B, C or D.")
    print("3. Each correct answer carries 1 mark.")
    print("=" * 45)


# Quiz Questions
questions = [
    {
        "question": "Which language is commonly used in AI?",
        "options": ["HTML", "Python", "CSS", "SQL"],
        "answer": "B"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing User"
        ],
        "answer": "A"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "B"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["input()", "print()", "output()", "show()"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["function", "define", "def", "fun"],
        "answer": "C"
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": ["List", "Tuple", "Set", "Dictionary"],
        "answer": "D"
    },
    {
        "question": "Which operator is used for equality comparison?",
        "options": ["=", "==", "!=", ">"],
        "answer": "B"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["if", "while", "for", "switch"],
        "answer": "C"
    },
    {
        "question": "What is the extension of a Python file?",
        "options": [".java", ".html", ".cpp", ".py"],
        "answer": "D"
    }
]


def play_quiz():
    score = 0
    total_questions = len(questions)

    print("\nQuiz is starting!\n")

    for index, q in enumerate(questions, start=1):

        print("-" * 45)
        print(f"Question {index}: {q['question']}")

        # Display options
        for i, option in enumerate(q["options"]):
            print(f"{chr(65 + i)}. {option}")

        # Input validation
        while True:
            answer = input("\nEnter your answer (A/B/C/D): ")
            answer = answer.strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break
            else:
                print("Invalid input! Please enter A, B, C or D.")

        # Check answer
        if answer == q["answer"]:
            print("Correct Answer!")
            score += 1
        else:
            correct_option = ord(q["answer"]) - 65
            correct_answer = q["options"][correct_option]
            print("Wrong Answer!")
            print("Correct answer:", q["answer"], "-", correct_answer)

    # Calculate percentage
    percentage = (score / total_questions) * 100

    # Display final result
    print("\n" + "=" * 45)
    print("               QUIZ RESULT")
    print("=" * 45)

    print(f"Total Questions : {total_questions}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {total_questions - score}")
    print(f"Final Score     : {score}/{total_questions}")
    print(f"Percentage      : {percentage:.2f}%")

    # Performance evaluation
    if percentage >= 80:
        print("Performance: Excellent!")
    elif percentage >= 60:
        print("Performance: Very Good!")
    elif percentage >= 40:
        print("Performance: Good! Keep Practicing.")
    else:
        print("Performance: Needs Improvement.")

    print("=" * 45)


# Main program with replay option
def main():

    display_welcome()

    while True:
        play_quiz()

        replay = input("\nDo you want to play again? (Y/N): ")
        replay = replay.strip().upper()

        while replay not in ["Y", "N"]:
            print("Invalid input! Enter Y or N.")
            replay = input("Play again? (Y/N): ").strip().upper()

        if replay == "N":
            print("\nThank you for playing Quiz Game!")
            print("Goodbye!")
            break


# Program execution
if __name__ == "__main__":
    main()
