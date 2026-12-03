import requests
import html
import random
import sys

API_URL = "https://opentdb.com/api.php"
TIMEOUT = 10

def get_questions():
    """Gets five random multiple-choice questions from the API"""
    try:
        response = requests.get(
            API_URL,
            params={"amount": 5, "type": "multiple"},
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        print("Error: Unable to connect to the trivia API.")
        print("Please check your internet connection and try again.")
        return None

    if data.get("response_code") != 0:
        print("Error: Too many requests have been made to the trivia API.")
        print("Please wait before trying again.")
        return None

    return data.get("results")

def prepare_answers(question):
    """Combines, decodes, and shuffles the four answer choices"""
    choices = question["incorrect_answers"] + [question["correct_answer"]]
    choices = [html.unescape(answer) for answer in choices]
    random.shuffle(choices)
    return choices

def get_user_answer(choice_count):
    """Prompts until the player enters a valid number"""
    prompt = f"\nEnter your answer (1-{choice_count}): "
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and 1 <= int(raw) <= choice_count:
            return int(raw)
        print(f"Invalid input. Please enter a number from 1 to {choice_count}.")

def ask_question(number, total, question):
    """Displays question and gets the answer then updates the score"""
    choices = prepare_answers(question)

    print(f"\nQuestion {number} of {total}")
    print(f"Category: {html.unescape(question['category'])}")
    print(f"Difficulty: {question['difficulty'].capitalize()}\n")
    print(html.unescape(question["question"]))
    for index, choice in enumerate(choices, start=1):
        print(f"{index}. {choice}")

    correct = html.unescape(question["correct_answer"])
    if choices[get_user_answer(len(choices)) - 1] == correct:
        print("Correct!")
        return True

    print("Incorrect!")
    print(f"The correct answer was: {correct}")
    return False

def display_results(correct_count, total):
    """Calculates and displays the final results"""
    print("\n========================================")
    print("              FINAL RESULTS")
    print("========================================")
    print(f"Total Questions:  {total}")
    print(f"Correct Answers:  {correct_count}")
    print(f"Incorrect Answers:  {total - correct_count}")
    print(f"Percentage Score:  {correct_count / total * 100:.1f}%")
    print("\nThank you for playing Trivia Challenge!")
    print("========================================")

def main():
    """Controls the trivia challenge game"""
    print("========================================")
    print("            TRIVIA CHALLENGE")
    print("========================================")
    print("Retrieving trivia questions...")

    questions = get_questions()
    if questions is None:
        print("Program ended.")
        sys.exit(1)

    total = len(questions)
    print(f"{total} questions successfully retrieved!")

    correct_count = 0
    for number, question in enumerate(questions, start=1):
        if ask_question(number, total, question):
            correct_count += 1
        print(f"Current Score: {correct_count}/{number}")

    display_results(correct_count, total)

if __name__ == "__main__":
    main()