import random

def set_mode(mode):
    """Set the operations and number range based on the mode."""
    modes = {
        "demo": (['+'], 5),
        "easy": (['+', '-'], 10),
        "medium": (['+', '-'], 10),
        "hard": (['+', '-', '*'], 20),
    }
    if mode not in modes:
        raise ValueError("Invalid mode selected.")
    return modes[mode]

def generate_question(operations, num_range):
    """Generate a random math question."""
    operation = random.choice(operations)
    num1, num2 = random.randint(0, num_range), random.randint(0, num_range)


    question = f"{num1} {operation} {num2}"
    correct_answer = eval(question)  
    return question, correct_answer

def play_game(operations, num_range, num_questions, session_id):
    """Play the game and collect results."""
    correct_count = 0
    results = []

    for i in range(num_questions):
        question, correct_answer = generate_question(operations, num_range)
        print(f"Q{i + 1}: {question} = ", end=" ")
        try:
            user_input = int(input())
        except ValueError:
            user_input = None
            print("Invalid input! Treating as incorrect.")

        is_correct = user_input == correct_answer
        correct_count += is_correct
        status = "Correct √" if is_correct else f"Incorrect X (Correct: {correct_answer})"
        results.append((question, user_input, status))

    # Display the results
    display_results(results, correct_count, num_questions, session_id)
    return results, correct_count

def display_results(results, correct_count, total_questions, session_id):
    """Display the results of the game."""
    print("\nResults:")
    for i, (question, user_answer, status) in enumerate(results, 1):
        print(f"Q{i}: {question} = {user_answer if user_answer is not None else 'No Answer'} ({status})")
    
    accuracy = (correct_count / total_questions) * 100
    print(f"\nSession {session_id} - Game Over! Correct: {correct_count}/{total_questions}")
    print(f"Accuracy: {accuracy:.2f}%")
