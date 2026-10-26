#Create a quiz application that asks the user multiple-choice questions and provides feedback on their answers.
#This will help you practice working with lists, conditionals, and user input.

# TODO: Create a list to hold all the questions.
#   - Each item in the list is one question.
#   - Each question needs: the question text, a list of options (e.g. A-D),
#     and the correct answer.
#   - A dictionary per question works well for this (a list of dictionaries).
#   - Start with 3-5 questions.


def display_question(question, number):
    # 1. Print the question number and the question text.
    # 2. Loop through the question's options and print each one on its own line,
    #    with its letter in front (e.g. "A) ...").
    pass


def get_answer(valid_options):
    # 1. Ask the user for their answer, strip spaces and change it to one case
    #    (so "a" and "A" both count).
    # 2. If the answer isn't one of the valid options, print a message and
    #    ask again (a loop that only stops on valid input).
    # 3. Return the valid answer.
    pass


def check_answer(user_answer, correct_answer):
    # 1. Compare the user's answer to the correct one.
    # 2. If it's right, print positive feedback.
    # 3. If it's wrong, print that it's wrong AND show the correct answer.
    # 4. Return True or False so the caller can update the score.
    pass


def show_results(score, total):
    # 1. Print the final score, e.g. "You got 3 out of 5".
    # 2. Work out the percentage.
    # 3. Print a different message depending on how well they did
    #    (e.g. perfect score / passed / try again).
    pass


def run_quiz():
    # 1. Set the score to 0.
    # 2. Loop through the questions list (enumerate gives you the question number).
    # 3. For each question: display it, get the answer, check it.
    # 4. If check_answer returned True, add 1 to the score.
    # 5. After the loop, call show_results with the score and the number of questions.
    pass


def main():
    # 1. Print a welcome message and how the quiz works.
    # 2. Call run_quiz().
    # 3. Ask whether the user wants to play again.
    # 4. If yes, run the quiz again (a loop); if no, print goodbye and stop.
    pass


# Stretch goals (once everything above works):
#   - Shuffle the question order each time (the random module).
#   - Keep a list of the questions the user got wrong and review them at the end.
#   - Load the questions from a file (e.g. json) instead of writing them in the code.
#   - Add categories or difficulty levels and let the user pick one.


main()
