# MathsBro 

A console-based mathematical quiz game developed in Python as part of the **DOC334 – Computer Programming** module at the **Informatics Institute of Technology (IIT), Sri Lanka**.

MathsBro generates random arithmetic questions based on the selected difficulty level and evaluates the player's answers. The program also records game sessions in text files and provides an optional HTML format for viewing previous game results.

## Academic Information

**Module:** DOC334 – Computer Programming<br>
**Programme:** Foundation Certificate in Higher Education<br>
**Institution:** Informatics Institute of Technology (IIT), Sri Lanka<br>
**Assignment Type:** Individual Coursework<br>
**Programming Language:** Python 3.x

## Features

* Console-based mathematical quiz game
* Multiple difficulty levels
* Randomly generated arithmetic questions
* Addition, subtraction, and multiplication operations
* Immediate answer validation
* Displays the correct answer for incorrect responses
* Calculates the player's score and percentage
* Allows multiple games within a single session
* Saves game session history to `.txt` files
* Generates unique result filenames using date, time, and random numbers
* Stores question, answer, correctness, and score information
* Optional HTML result generation
* Displays previous game results in a web browser
* Uses separate Python modules for game logic and file operations
* Command-line arguments for selecting difficulty levels

## Game Modes

| Mode   | Command                | Questions | Operations    | Number Range |
| ------ | ---------------------- | --------: | ------------- | -----------: |
| Demo   | `python mathbro.py`    |         3 | `+`           |          0–5 |
| Easy   | `python mathbro.py -e` |         5 | `+`, `-`      |         0–10 |
| Medium | `python mathbro.py -m` |        10 | `+`, `-`      |         0–10 |
| Hard   | `python mathbro.py -h` |        10 | `+`, `-`, `*` |         0–20 |

### `mathbro.py`

The main program that:

* Handles command-line arguments
* Selects the game mode
* Controls the game session
* Runs the quiz
* Displays results
* Handles the replay option

### `game/game_logic.py`

Contains the core game logic, including:

* Difficulty configuration
* Random question generation
* Arithmetic calculations
* Answer checking
* Score calculation

### `game/file_operations.py`

Handles file-related operations, including:

* Saving game session results
* Generating unique text filenames
* Creating HTML result files
* Appending multiple game results to a session file

## How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project directory

```bash
cd MathsBro
```

### 3. Run Demo Mode

```bash
python mathbro.py
```

### 4. Run Easy Mode

```bash
python mathbro.py -e
```

### 5. Run Medium Mode

```bash
python mathbro.py -m
```

### 6. Run Hard Mode

```bash
python mathbro.py -h
```

## Example

```text
Welcome to MathsBro!

Question 1: 3 + 5 = 8
Correct!

Question 2: 7 + 4 = 10
Incorrect!
The correct answer is 11.

--------------------------------
Quiz Summary
--------------------------------
Total Questions: 3
Correct Answers: 2
Marks: 66.7%
Difficulty Level: Demo
--------------------------------

Session results saved successfully.
Would you like to play again? (yes/no):
```

## Result Files

After playing the game, the program saves the session history to a text file.

The filename follows this format:

```text
YYYYMMDD_HHMM_XXX.txt
```

Example:

```text
20241125_2041_460.txt
```

The saved results contain information such as:

* Session date
* Session time
* Session number
* Game mode
* Questions
* User answers
* Correct/incorrect status
* Correct answers
* Total questions
* Number of correct answers
* Percentage/marks

## HTML Results

The project also includes an HTML result feature that allows saved game history to be viewed in a web browser.

The HTML output includes:

* Quiz Results heading
* Date and time
* Session number
* Questions and answers
* Correct/incorrect results
* Correct answers
* Total questions
* Correct answers
* Percentage
* Difficulty level
* Multiple sessions separated clearly

## Testing

The program was tested using different test cases covering:

* Command-line argument validation
* Difficulty mode selection
* Random question generation
* Correct answers
* Incorrect answers
* Score calculation
* Percentage calculation
* Text-file generation
* File naming
* Session numbering
* Multiple games in one session
* Game history
* HTML file generation
* HTML result appending

Both positive and negative test cases were considered during development.

## Programming Concepts Used

This project demonstrates several fundamental Python programming concepts:

* Variables and data types
* Conditional statements
* Loops
* Functions
* Lists and data structures
* Modules
* Import statements
* Random number generation
* Command-line arguments
* String formatting
* Exception handling
* File handling
* Text-file processing
* HTML generation
* Modular programming

## Learning Outcomes

Through this project, I developed practical experience in:

* Designing a console-based Python application
* Breaking a program into reusable modules
* Working with command-line arguments
* Generating and processing random data
* Implementing user input validation
* Calculating and displaying results
* Reading and writing text files
* Managing multiple game sessions
* Generating HTML output
* Testing and debugging Python programs

## Assignment

This project was developed as an individual coursework assignment for:

**DOC334 – Computer Programming**  
**Foundation Certificate in Higher Education**  
**Informatics Institute of Technology (IIT), Sri Lanka**

## 👩‍💻 Author

**Yahani Chalakshana Dissanayake**

Foundation Certificate in Higher Education  
Informatics Institute of Technology (IIT), Sri Lanka
