import json
import random
import os
from database import create_tables, add_user, verify_user, save_score, get_leaderboard

def load_questions(filename):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, filename)
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def signup():
    print("\n--- Signup ---")
    username = input("Choose a username: ").strip()
    password = input("Choose a password: ").strip()
    success = add_user(username, password)
    if success:
        print("✅ Signup successful! Please login now.")
    else:
        print("❌ Username already exists. Try a different one.")

def login():
    print("\n--- Login ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    user = verify_user(username, password)
    if user:
        print(f"✅ Welcome back, {username}!")
        return user[0]  # user_id
    else:
        print("❌ Invalid username or password.")
        return None

def run_quiz(questions, user_id, num_questions=10):
    score = 0
    selected_questions = random.sample(questions, min(num_questions, len(questions)))

    for idx, q in enumerate(selected_questions, start=1):
        print(f"\nQ{idx}: {q['question']}")
        for i, choice in enumerate(q["choices"], start=1):
            print(f"  {i}. {choice}")

        try:
            answer = int(input("Your answer (1-4): "))
            if q["choices"][answer - 1].strip().lower() == q["answer"].strip().lower():
                print("✅ Correct!")
                score += 1
            else:
                print(f"❌ Wrong! Correct answer: {q['answer']}")
        except (ValueError, IndexError):
            print("⚠️ Invalid input. Skipping question.")

    print(f"\n🎉 Quiz completed! Your score: {score}/{num_questions}")

    # Save score to DB
    save_score(user_id, score)

def show_leaderboard():
    print("\n🏆 Leaderboard Top Scores:")
    leaderboard = get_leaderboard()
    if leaderboard:
        for idx, (username, score) in enumerate(leaderboard, start=1):
            print(f"{idx}. {username}: {score}")
    else:
        print("No scores available yet.")

def main():
    create_tables()  # make sure DB and tables exist
    questions = load_questions("quiz_questions.json")

    print("Welcome to CS Quiz!")
    while True:
        choice = input("\nChoose:\n1. Signup\n2. Login\n3. Exit\n. ").strip()
        if choice == "1":
            signup()
        elif choice == "2":
            user_id = login()
            if user_id:
                run_quiz(questions, user_id)
                show_leaderboard()
                break
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()