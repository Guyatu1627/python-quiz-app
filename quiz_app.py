import json

# 1. Define Question class
class Question:
    def __init__(self, prompt, options, answer):
        """
        Represents a single quiz question.
        :param prompt: The question text.
        :param options: A list of possible answers.
        :param answer: The correct answer (string).
        """
        self.prompt = prompt
        self.options = options
        self.answer = answer


# 2. Define Quiz class
class Quiz:
    def __init__(self, questions):
        """
        Represents the entire quiz.
        :param questions: A list of Question objects.
        """
        self.questions = questions
        self.score = 0

    def run(self, username):
        """Runs the quiz for the user."""
        print(f"\nWelcome {username}! Let's start the quiz.\n")

        for i, question in enumerate(self.questions, 1):
            print(f"Q{i}: {question.prompt}")
            for idx, option in enumerate(question.options, 1):
                print(f"{idx}. {option}")

            # Get user input
            choice = input("Your answer (1-4): ")

            # Validate input
            if choice.isdigit() and 1 <= int(choice) <= len(question.options):
                chosen_option = question.options[int(choice) - 1]
                if chosen_option.lower() == question.answer.lower():
                    print("✅ Correct!\n")
                    self.score += 1
                else:
                    print(f"❌ Wrong! Correct answer: {question.answer}\n")
            else:
                print("Invalid choice! Skipping question.\n")

        print(f"Quiz finished! Your score: {self.score}/{len(self.questions)}")
        self.save_results(username)

    def save_results(self, username):
        """Saves user score into results.json"""
        result = {"username": username, "score": self.score}

        try:
            with open("results.json", "r") as f:
                data = json.load(f)  # Load existing results
        except FileNotFoundError:
            data = []

        data.append(result)

        with open("results.json", "w") as f:
            json.dump(data, f, indent=4)

        print("Results saved to results.json")


# 3. Prepare quiz questions
questions = [
    Question("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], "Paris"),
    Question("Which language is this quiz written in?", ["Java", "Python", "C++", "Ruby"], "Python"),
    Question("What is 5 + 3?", ["5", "8", "10", "12"], "8"),
    Question("Which library is used for data analysis in Python?", ["NumPy", "Pandas", "Matplotlib", "TensorFlow"], "Pandas"),
    Question("Who developed Python?", ["Guido van Rossum", "Elon Musk", "Bill Gates", "Mark Zuckerberg"], "Guido van Rossum"),
]

# 4. Run the quiz
if __name__ == "__main__":
    username = input("Enter your name: ")
    quiz = Quiz(questions)
    quiz.run(username)
