# Tic-Tac-Toe

A simple Tic-Tac-Toe game built with Python and Pygame.

## Features
- **Play vs Friend:** Local 2-player mode.
- **Play vs AI:** Single-player mode against a random-move AI opponent (with a 1-second thinking delay).
- **Symbol Choice:** Player 1 can choose to play as X or O.

## Requirements
- Python 3
- pygame (or pygame-ce)

Install Pygame:
pip install pygame

## How to Run
Make sure assets/x.png and assets/o.png exist in the project folder, then run:
python main.py

## Files
- main.py — Main game loop and state management.
- config.py — Window size, padding, fonts, colors, and AI delay settings.
- menu_handler.py — Start menu, symbol selection, and end screen UI.
- grid_handler.py — Grid rendering, symbol drawing, and click-to-cell conversion.
- game_handler.py — Turn logic, move validation, and win/draw detection.
- bot.py — Simple AI opponent logic.
