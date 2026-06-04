# Unbeatable TicTacToe - AI

![Project Status](https://img.shields.io/badge/status-completed-green)
![Language](https://img.shields.io/badge/python-3.x-blue)
![Framework](https://img.shields.io/badge/pygame-2.0%2B-orange)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## 📖 Overview
**Unbeatable TicTacToe - AI** is a graphical desktop application developed for the **CENG3511: Artificial Intelligence** course. It implements the classic game of Tic-Tac-Toe where a human player competes against an Artificial Intelligence opponent.

The project utilizes the **Minimax Search Algorithm** to evaluate all possible scenarios, guaranteeing that the AI will either win or draw. This deterministic strategy makes the AI an unbeatable opponent.

## ✨ Key Features
* **Unbeatable AI Opponent:** Implements a recursive Minimax algorithm to ensure a 100% loss avoidance rate.
* **Interactive GUI:** Features a clean, responsive graphical interface built with Pygame.
* **Real-time Decision Making:** The entire game tree is searched up to 9 moves deep almost instantaneously, resulting in zero latency.
* **Game States Visualization:** Automatically detects and displays win, lose, and draw states with color-coded feedback.

## 🛠️ Tech Stack
* **Language:** Python
* **Algorithm:** Minimax Search Algorithm
* **GUI Library:** Pygame
* **Math/Array Operations:** NumPy

## 📂 Project Structure
```text
tictactoe-ai/
├── tictactoe.ai.py                     # Main application logic, GUI, and Minimax algorithm
├── tictactoe.ai.project_description.docx # Original project assignment documentation
└── README.md                           # Project documentation
🚀 Installation & Setup
To run this project locally, follow these steps:

1. Clone the Repository
Bash
git clone [https://github.com/your-username/tictactoe-ai.git](https://github.com/your-username/tictactoe-ai.git)
cd tictactoe-ai
2. Install Dependencies
This project requires Python, pygame, and numpy. Install the required libraries using pip:

Bash
pip install pygame numpy
3. Run the Application
Start the game from your terminal:

Bash
python tictactoe.ai.py
📊 Usage Guide
Make Move: Mouse Left Click on an empty cell to place your "O". The human player (Player 1) always goes first. The AI (Player 2) plays as "X".

Restart Game: Press the "R" key on the keyboard to reset the board and start a new game.

Quit Game: Press the "Esc" key or click the window's close button (X) to exit the application.

View Results: The game will automatically display the outcome ("You won!", "AI won!", or "Draw!") with color-coded text and lines.

🤝 Author
Name: Abdullah Özdemir / 220709002

Course: CENG3511 - Artificial Intelligence