import pygame as pg

import config

class GameHandler:

    # actual "backend" grid
    def __init__(self, grid):

        self.grid = grid
        self.turn = 1
        self.p1_symbol = None
        self.p2_symbol = None
        self.winner = None

    def start_game(self, p1_symbol, p2_symbol):

        for row in range(3):
            for col in range(3):
                self.grid[row][col] = None

        self.turn = 1
        self.p1_symbol = p1_symbol
        self.p2_symbol = p2_symbol
        self.winner = None

    def get_current_symbol(self):

        # odd = player 1, even = player 2 / ai
        if self.turn % 2 != 0:
            return self.p1_symbol
        else:
            return self.p2_symbol

    def make_move(self, row, col):

        if self.grid[row][col] != None:
            return "INVALID_MOVE"

        self.grid[row][col] = self.get_current_symbol()
        return "VALID_MOVE"

    def check_win(self):

        # you can't win before having placed three symbols, so 3 + 2 = 5
        if (self.turn < 5):
            self.turn += 1
            return "UNFINISHED_MATCH"

        symbol = self.get_current_symbol()
        grid = self.grid

        lines = (
            list(grid)                              # creates a new list with the same 3 rows as grid
            + [list(col) for col in zip(*grid)]     # zip extracts the columns and *grid = grid[0], grid[1], grid[2]
            + [[grid[i][i] for i in range(3)],      # grid[0][0], grid[1][1], grid[2][2] (first diagonal)
               [grid[i][2-i] for i in range(3)]]    # grid[0][2], grid[1][1], grid[2][0] (second diagonal)
        )
        # lines = 3 row from original grid + 3 columns + 2 diagonals

        for line in lines:
            if all(cell == symbol for cell in line):
                if symbol == self.p1_symbol:
                    return "PLAYER_1_WIN"
                return "PLAYER_2_WIN"

        # nobody won at the last turn
        if self.turn == 9:
            return "DRAW"

        # increment turn here because this function is only called after a valid move
        self.turn += 1
        return "UNFINISHED_MATCH"
