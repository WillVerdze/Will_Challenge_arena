import time 
test = {
    "History": {
        "easy": [
            {"question": "Who was the first president of Cameroon?",
             "options": ["Paul Biya", "Ahmadou Ahidjo", "John Fru Ndi"],
             "answer": 1},
            {"question": "When did World War 2 end?",
             "options": ["1990", "1911", "1945"],
             "answer": 2},
            {"question": "Who is Nachtigal?",
             "options": ["French", "German", "British"],
             "answer": 1},
            {"question": "What is Rio dos Cameros?",
             "options": ["Fish", "Spider", "Prawn"],
             "answer": 2},
            {"question": "Which country first annexed Cameroon?",
             "options": ["Germany", "Britain", "France"],
             "answer": 0},
        ],
        "hard": [
            {"question": "Who was the first president of Cameroon?",
             "options": ["George Washington", "Thomas Jefferson", "Abraham Lincoln"],
             "answer": 0},
            {"question": "In what year did the Great Fire of London occur?",
             "options": ["1665", "1666", "1657"],
             "answer": 1},
            {"question": "When was the Rosetta stone discovered?",
             "options": ["1799", "1801", "1802"],
             "answer": 0},
            {"question": "Who was the first president of Cameroon?",
             "options": ["Paul Biya", "Ahmadou Ahidjo", "John Fru Ndi"],
             "answer": 1},
            {"question": "French Revolution started in?",
             "options": ["1776", "1789", "1804"],
             "answer": 1},
        ]
    },
    "Science": {
        "easy": [
            {"question": "Water's chemical formula?",
             "options": ["H2O", "O2", "CO2", "H2"],
             "answer": 0},
            {"question": "Sun is a ...?",
             "options": ["Planet", "Star", "Asteroid", "Galaxy"],
             "answer": 1},
            {"question": "Earth has how many moons?",
             "options": ["1", "2", "3", "4"],
             "answer": 0},
            {"question": "Which gas do we breathe?",
             "options": ["CO2", "O2", "H2", "N2"],
             "answer": 1},
            {"question": "Humans are ...?",
             "options": ["Omnivores", "Carnivores", "Herbivores", "Insectivores"],
             "answer": 0},
        ],
        "hard": [
            {"question": "Speed of light (km/s)?",
             "options": ["200,000", "300,000", "150,000", "400,000"],
             "answer": 1},
            {"question": "Atomic number of Oxygen?",
             "options": ["6", "7", "8", "9"],
             "answer": 2},
            {"question": "Which planet has the most moons?",
             "options": ["Jupiter", "Saturn", "Mars", "Neptune"],
             "answer": 1},
            {"question": "Gas used in balloons?",
             "options": ["Hydrogen", "Helium", "Oxygen", "Nitrogen"],
             "answer": 1},
            {"question": "Main gas in Earth's atmosphere?",
             "options": ["O2", "CO2", "N2", "H2"],
             "answer": 2},
        ]
    },
    "Math": {
        "easy": [
            {"question": "2 + 2 = ?",
             "options": ["3", "4", "5", "6"],
             "answer": 1},
            {"question": "5 * 2 = ?",
             "options": ["7", "8", "10", "12"],
             "answer": 2},
            {"question": "10 - 4 = ?",
             "options": ["5", "6", "7", "8"],
             "answer": 1},
            {"question": "3 * 3 = ?",
             "options": ["6", "7", "8", "9"],
             "answer": 3},
            {"question": "15 / 3 = ?",
             "options": ["3", "4", "5", "6"],
             "answer": 2},
        ],
        "hard": [
            {"question": "12 * 12 = ?",
             "options": ["124", "144", "122", "132"],
             "answer": 1},
            {"question": "√81 = ?",
             "options": ["7", "8", "9", "10"],
             "answer": 2},
            {"question": "15^2 = ?",
             "options": ["215", "220", "225", "230"],
             "answer": 2},
            {"question": "100 / 4 = ?",
             "options": ["20", "25", "30", "40"],
             "answer": 1},
            {"question": "50% of 80 = ?",
             "options": ["30", "40", "50", "60"],
             "answer": 1},
        ]
    }
}


def run_quiz():
    print("=== Welcome to the Quiz! ===")

    # 1. Show categories
    categories = list(test.keys())
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")
    cat_choice = int(input("Choose a category (number): ")) - 1
    category = categories[cat_choice]

    # 2. Choose difficulty
    difficulty = input("Choose difficulty (easy/hard): ").lower()
    if difficulty not in test[category]:
        difficulty = "easy"
        
    questions = test[category][difficulty]
    score = 0

    # 3. Get questions
    questions = test[category][difficulty]
    score = 0

    # 4. Ask questions
    for i, q in enumerate(questions, start=1):
        print(f"\nSelected: {category} ({difficulty.capitalize()})")
        print(f"Question {i}/{len(questions)}: {q['question']}")

        # Progress bar
        progress = int((i / len(questions)) * 10) 
        print(f"[{'█' * progress}{'░' * (10 - progress)}] {int((i/len(questions))*100)}% Complete\n")

        # Show options A, B, C, D
        for j, option in enumerate(q['options']):
            print(f"{chr(65+j)}) {option}", end="    ")
        print()

        t1 = time.time()
        ans = input("\nYour answer (A-D): ").upper().strip()
        elapsed = round(time.time() - t1, 2)

        ans_index = ord(ans) - 65 if ans in ["A", "B", "C", "D"] else -1

        if ans_index == q['answer']:
            print(f"\nCorrect! (+10 points)\nTime: {elapsed} seconds")
            score += 10
        else:
            correct_letter = chr(65 + q['answer'])
            print(f"\nWrong Anwser\n Correct answer: {correct_letter}) {q['options'][q['answer']]}")
            print(f"Time: {elapsed} seconds")

    total_points = len(questions) * 10
    print("\n=== QUIZ COMPLETE ===")
    print(f"FINAL SCORE: {score}/{total_points} ({score//10}/{len(questions)} correct)")

run_quiz()
