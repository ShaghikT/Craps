# Craps Game (Python)

## Overview
This mini-project is an implementation of the classic Craps dice game using Python.  
The purpose of the project is to apply fundamental programming concepts in a practical scenario involving user interaction and game logic.

---

## Game Rules

1. The player rolls two dice.
2. On the first roll:
   - If the sum is 7 or 11, the player wins.
   - If the sum is 2, 3, or 12, the player loses (craps).
3. If the sum is 4, 5, 6, 8, 9, or 10:
   - This value becomes the "goal" number.
4. The player continues rolling until:
   - The goal number is rolled again (win), or
   - A 7 is rolled before the goal (lose).

---

## Requirements

- The program is written in Python  
- Uses the built-in `random` library  
- Uses:
  - while loop  
  - conditions (if / else)  
  - print function  
  - custom functions  

---

## Features

- Simulates rolling two dice using random numbers  
- Implements full Craps game logic  
- Goal-based gameplay after the first roll  
- Input validation for replay functionality  
- Allows the user to play multiple rounds  

---

## Code Structure and Design

The program is structured using multiple functions to separate responsibilities such as:
- Dice rolling logic  
- Game flow control  
- User interaction  

This approach improves readability and maintainability.

The design partially follows the **SOLID principles**, particularly:

- **Single Responsibility Principle (SRP):**  
  Functions are designed to handle specific tasks, making the code easier to understand and modify.

While full SOLID implementation is not necessary for a project of this size, the structure reflects an effort toward clean and modular design.

---

## How to Run

1. Install Python  
2. Open a terminal in the project folder  
3. Run the program:

```bash
python Craps.py