import json
import random as rnd

def main():
    current_data = load_data()
    questions = [Question(x["kana"],
                          x["romaji"],
                          x["script"],
                          x["category"],
                          x["times_seen"],
                          x["times_correct"])
                          for x in current_data]

    while True:

        try:
            action = int(input("""Katakana & Hiragana Studying(Select an option ex. 1,2,3,...)

            1. Start quiz
            2. Show stats List questions in this and stats like suggested. 
            3. Save progress
            4. Exit
            Input: """))

        except ValueError:
            print("Invalid input. Please try again.")
            continue
        if action not in range(1, 5):
            print("Invalid input. Please try again.")
            continue

        if action == 1:
            start_quiz(questions)
        elif action == 2:
            show_stats(questions)
        elif action == 3:
            save_progress(questions)
        elif action == 4:
            save_progress(questions)
            break
        else:
            continue


#kana, romaji, script

def load_data() -> list[dict]:
    try:
        with open("current_data.json", "r", encoding= "utf-8") as f:
            current_data = json.load(f)
    except FileNotFoundError:
        with open("kana_data.json", "r", encoding= "utf-8") as f:
            current_data =json.load(f)

        for x in current_data:
            x["times_seen"] = 0
            x["times_correct"] = 0
    return current_data


#plan for japansese studying
#1) load the data
#2) build a repeating menu
#3)record data at the end of the loop to keep track or update track
#4)graph it
#5)possibly find a way to make a actual menu to make it bigger since current is tiny.

class Question:
    def __init__(self, kana, answer, script, category, times_seen=0, times_correct=0):
        self.kana = kana
        self.answer = answer
        self.script = script
        self.category = category
        self.times_seen = times_seen
        self.times_correct = times_correct

    def __str__(self):
        return f"Kana: {self.kana}, Romaji: {self.answer}, times_seen: {self.times_seen}, times_correct: {self.times_correct}, accuracy: {self.accuracy_percentage():.2f}%"

    def correct_answer(self) -> None:
        self.times_correct += 1

    def seen_question(self) -> None:
        self.times_seen += 1

    def accuracy_percentage(self) -> float:
        if self.times_seen == 0:
            return 0.0

        return (self.times_correct / self.times_seen) * 100

    def to_dict(self) -> dict:
        return {
            "kana": self.kana,
            "romaji": self.answer,
            "script": self.script,
            "category": self.category,
            "times_seen": self.times_seen,
            "times_correct": self.times_correct,
        }

def save_progress(questions: list[Question]) -> None:
    current_data = [x.to_dict() for x in questions]
    with open("current_data.json", "w", encoding="utf-8") as f:
        json.dump(current_data, f, ensure_ascii= False, indent=2)

def start_quiz(questions: list[Question]) -> None:
    answer1 = None
    answer2 = None
    while True:
        try:
            answer1 = int(input("""Do you Want to do Kana -> Romaji or Romaji -> kana or quit
            1. Kana -> Romaji
            2. Romaji -> kana
            3. Quit
            Input: """))
        except ValueError:
            print("Please enter a number between 1-3.")
            continue
        if answer1 not in range(1,4):
            print("Please enter a number between 1-3.")
            continue
        if answer1 == 3:
            return

        try:
            answer2 = int(input("""Do you Want to study Katakana, Hiragana, or Both.
            1. Katakana
            2. Hiragana
            3. Both
            Input: """))
        except ValueError:
            print("Please enter a number between 1-3.")
            continue
        if answer2 not in range(1,4):
            print("Please enter a number between 1-3.")
            continue

        selected_questions = generate_questions(answer2, questions)

        break

    while True:
        print("Lets Start!")
        str_question, obj_question  = get_question(selected_questions, answer1)

        try:
            answer = int(input("""Get the question or quit 
            1. Get Question
            2. Quit
            Input: """))
        except ValueError:
            print("Please enter a number between 1-2.")
            continue
        if answer not in range(1,3):
            print("Please enter a number between 1-2.")
            continue

        if answer == 2:
            break


        ans = input(f"""Here is the Question:"
        {str_question}
        
        Stats: 
            Times Seen: {obj_question.times_seen}, 
            Times Correct: {obj_question.times_correct}, 
            Accuracy Percentage: {obj_question.accuracy_percentage()}
            
        Input: """)
        ans = ans.strip().lower()
        obj_question.seen_question()
        if answer1 == 1:
            if obj_question.answer == ans:
                obj_question.correct_answer()
                print("Correct!")
            else:
                print(f"The Correct Answer was: {obj_question.answer}")
        elif answer1 == 2:
            if obj_question.kana == ans:
                obj_question.correct_answer()
                print("Correct!")
            else:
                print(f"The Correct Answer was: {obj_question.kana}")

        save_progress(questions)



def generate_questions(choice: int, question: list[Question]) -> list[Question]:
    if choice == 1:
        return [x for x in question if x.script == 'katakana']
    elif choice == 2:
        return [x for x in question if x.script == 'hiragana']
    else:
        return question


def get_question(lst: list[Question], choice: int) -> tuple[str, Question]:
    result = rnd.choice(lst)

    if choice == 1:

        formatted_question = f"What is the romaji of {result.kana}?"
    elif choice == 2:
        formatted_question = f"What is the kana of {result.answer}?"
    else:
        formatted_question = str(result)
    return formatted_question, result

def show_stats(questions: list[Question]) -> None:
    #have options, view all questions, basic stats for all questions total questions accuracy seen accuracy in total, and specifc for katakana and hirgana weakest x questions sorted by worst accuracy as long as its not 0
    ans = None
    while True:
        while True:
            try:
                ans = int(input("""What stats do you want to see?
                1.Show Stats
                2.Show all questions and their specific stats
                3.Show your worst X questions. 
                4.Quit
                Input: """))

            except ValueError:
                print("Please enter a number between 1-4.")
                continue
            if ans not in range(1,5):
                print("Please enter a number between 1-4.")
                continue
            if ans == 4:
                return

            break

        if ans == 1:
            total_correct = sum(ques.times_correct for ques in questions)
            total_seen = sum(ques.times_seen for ques in questions)
            overall_accuracy = (total_correct / total_seen) * 100 if total_seen != 0 else 0
            hiri_lst = filter_questions("hiragana", questions)
            kata_lst = filter_questions("katakana", questions)

            hiri_cor = sum(ques.times_correct for ques in hiri_lst)
            hiri_seen = sum(ques.times_seen for ques in hiri_lst)
            hiri_accuracy = (hiri_cor / hiri_seen) * 100 if hiri_seen != 0 else 0

            kata_cor = sum(ques.times_correct for ques in kata_lst)
            kata_seen = sum(ques.times_seen for ques in kata_lst)
            kata_accuracy = (kata_cor / kata_seen) * 100 if kata_seen != 0 else 0

            print(f"Total Questions: {len(questions)}")
            print(f"Total Seen Questions: {total_seen}")
            print(f"Total Correct Answers: {total_correct}")
            print(f"Overall Accuracy: {overall_accuracy}%")
            print(f"Hiragana Accuracy: {hiri_accuracy}%")
            print(f"Katakana Accuracy: {kata_accuracy}%")

        elif ans == 2:
            print_questions(len(questions), questions)
        elif ans == 3:
            while True:
                try:
                    ans1 = int(input("""What worst do you want to see?
                    1.From All
                    2.From Katakana 
                    3.From Hiragana 
                    Input: """))

                except ValueError:
                    print("Please enter a number between 1-3.")
                    continue
                if ans1 not in range(1, 4):
                    print("Please enter a number between 1-3.")
                    continue
                break

            while True:

                try:
                    ans2 = int(input(f"""How Many Questions do you want to see? Between 1-{total_questions(questions)}
                    Input: """))

                except ValueError:
                    print("Please enter a integer")
                    continue
                if ans2 < 1 or ans2 > len(questions):
                    print("Please enter a valid integer")
                    continue

                break

            worst_questions(ans1, ans2, questions)

def worst_questions(x: int, y: int, questions: list[Question]) -> None:
    lst = []
    result = []
    if x == 1: #all
        lst = questions
    elif x == 2: #kata
        lst = filter_questions("katakana", questions)
    elif x == 3:
        lst = filter_questions("hiragana", questions)

    lst.sort(key= lambda que: que.times_correct / que.times_seen if que.times_seen != 0 else 0)

    print_questions(y, lst)

def print_questions(amount: int, questions: list[Question]) -> None:
    for index in range(amount):
        print(f"{index + 1}: {questions[index]}")

def total_questions(questions: list[Question]) -> int:
    return len(questions)

def filter_questions(filt: str, questions: list[Question]) -> list[Question]:
    if filt == 'katakana':
        return [x for x in questions if x.script == 'katakana']
    if filt == 'hiragana':
        return [x for x in questions if x.script == 'hiragana']
    print("unknown filter")
    return questions

if __name__ == "__main__":
    main()