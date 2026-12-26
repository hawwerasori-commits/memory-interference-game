# memory-interference-game
An interactive Python game with cognitive distractions in order to compare immediate memory retention and delayed memory retention.
# Memory Interference Game

This is an interactive Python game investigating how
cognitive distractions affect short-term memory.

## Project Overview

This independent software project explores the difference
between immediate and delayed memory retention through a
multiplayer number-guessing game acting as the cognitive distractions

## How It Works

1. The program generates five random numbers.
2. The user memorises and immediately recalls the numbers.
3. The user participates in a multiplayer number-guessing
   game, acting as a cognitive distraction.
4. After a 10-second delay, the user attempts to recall
   the original five numbers.

## Features
- Time module 
- Random number generation
- Multiplayer number-guessing game
- Membership operators
- Immediate and delayed memory testing
- Duplicate answer prevention
- Input validation and exception handling

## Technologies Used

- Python
- PyCharm
- PyInstaller

## Technical Challenges and Solutions

### Preventing Duplicate Answers

Implemented membership operators, conditional statements
and while loops to ensure each player enters a unique
number.

### Determining the Closest Guess

Used a lambda function alongside min() and abs() to
identify the player's guess closest to the randomly
generated number.

### Handling Invalid Inputs

Implemented exception handling to improve program
reliability and prevent invalid inputs from causing
unexpected crashes.

### Creating a Standalone Executable

Used PyInstaller to package the Python program into a
standalone executable, allowing users to run the game
without installing Python or PyCharm.

## How to Run

1. Install Python 3.
2. Download the project files.
3. Open a terminal in the project folder.
4. Run the following command:

    python "Guessing Game.py"

## Future Improvements

- Develop a graphical user interface (GUI).
- Introduce multiple difficulty levels.
- Store memory scores.
- Visualise memory performance using graphs.
## Gameplay Screenshots
### 1. Immediate Memory Recall

<img width="1422" height="670" alt="image(20261226-004416)" src="https://github.com/user-attachments/assets/2b9362b8-7dff-4e76-a7a7-10ffe67869d8" />

### 2. Multiplayer Game and Input Validation

<img width="757" height="721" alt="image(20261226-004501)" src="https://github.com/user-attachments/assets/40a6a526-1264-4cee-9d90-8e5577fcca33" />

### 3. Results and Delayed Memory Recall
<img width="1540" height="309" alt="image(20261226-004531)" src="https://github.com/user-attachments/assets/dd247bbb-2281-4ffe-ba07-253c28982a6d" />


## Author

Hawwera Sori
