import sys
from game.game_logic import set_mode, play_game
from game.file_operations import save_results

def main():
    # selecting to game modes
    mode = {"-e": "easy", "-m": "medium", "-h": "hard"}
    if len(sys.argv) > 1:
        mode_arg = sys.argv[1].lower()
        mode = mode.get(mode_arg, "demo")
    else:
        mode = "demo"

    # choosing number of questions based on the mode
    num_questions = 3 if mode == "demo" else (10 if mode in {"medium", "hard"} else 5)

    # game play
    operations, num_range = set_mode(mode)

    session_id = 1  # Start with session 1
    results = []  # Store all game results

    while True:
        print(f"\nStarting game in {mode.capitalize()} mode...")
        game_results, correct_count = play_game(operations, num_range, num_questions, session_id)
        results.extend(game_results)

        # Ask the user if they want to play again
        replay = input("Play again? (yes/no): ").strip().lower()
        if replay != "yes":
            print("Thank you for playing MathsBro!")
            save_results(results, session_id, mode, num_questions, correct_count)
            session_id += 1  # Increment session id for the next session
            results = []  # Clear results for the next session
            break

if __name__ == "__main__":
    main()
