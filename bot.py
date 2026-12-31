class AI_Opponent:

    def __init__(self, symbol):

        self.symbol = symbol

    def choose_move(self, grid):

        # extremely simple, picks the first available cell
        for row in range(3):
            for col in range(3):
                if grid[row][col] == None:
                    return row, col