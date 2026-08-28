from datetime import datetime
import random

def save_results(results, session_id, mode, num_questions, correct_count):
    """Save the game results to a .txt and .html file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    random_number = random.randint(100, 999)
    filename_txt = f"{timestamp}_{random_number}.txt"
    filename_html = f"{timestamp}_{random_number}.html"
    
    # Save as text file 
    with open(filename_txt, "w", encoding="utf-8") as file:
        file.write("MathsBro Game Results\n")
        file.write(f"Session ID: {session_id}\n")
        file.write(f"Date: {datetime.now().strftime('%Y-%m-%d')}\n")
        file.write(f"Time: {datetime.now().strftime('%H:%M:%S')}\n")
        file.write(f"Game Mode: {mode}\n")
        file.write(f"Total Questions: {num_questions}\n")
        file.write(f"Correct Answers: {correct_count}\n")
        file.write(f"Accuracy: {((correct_count / num_questions) * 100):.2f}%\n\n")
        
        for i, (question, user_answer, status) in enumerate(results, 1):
            file.write(f"Q{i}: {question} = {user_answer} ({status})\n")
        
    print(f"Results saved to {filename_txt}")
    
    # Save as simple HTML file
    with open(filename_html, "w", encoding="utf-8") as file:
        file.write("<h1>MathsBro Game Results</h1>")
        file.write(f"<p>Session ID: {session_id}</p>")
        file.write(f"<p>Date: {datetime.now().strftime('%Y-%m-%d')}</p>")
        file.write(f"<p>Time: {datetime.now().strftime('%H:%M:%S')}</p>")
        file.write(f"<p>Game Mode: {mode}</p>")
        file.write(f"<p>Total Questions: {num_questions}</p>")
        file.write(f"<p>Correct Answers: {correct_count}</p>")
        file.write(f"<p>Accuracy: {((correct_count / num_questions) * 100):.2f}%</p>")
        
        file.write("<h2>Results:</h2>")
        for i, (question, user_answer, status) in enumerate(results, 1):
            file.write(f"<p>Q{i}: {question} = {user_answer} ({status})</p>")
        
    print(f"Results saved to {filename_html}")
