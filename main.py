import pygame as pg

import config

from menu_handler import MenuHandler
from grid_handler import GridHandler
from game_handler import GameHandler

# automatically initalizes the display
pg.init()

screen = pg.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
pg.display.set_caption("TIC - TAC - TOE")
clock = pg.time.Clock()
running = True

grid = [
    [None, None, None],
    [None, None, None],
    [None, None, None]
]

menu_handler = MenuHandler(screen)
grid_handler = GridHandler(screen)
game_handler = GameHandler(grid)

# MENU, SYMBOL_CHOICE, GAME, END
program_state = "MENU"
# PVP_MATCH, AI_MATCH
match_type = None

while running:

    # 1 event management =============================================

    for event in pg.event.get():
        
        if event.type == pg.QUIT:

            running = False

        elif program_state == "MENU":

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                click = menu_handler.handle_button_click(event.pos, program_state)
                if click == "PVP_MATCH" or click == "AI_MATCH":
                    program_state = "SYMBOL_CHOICE"
                    if click == "PVP_MATCH":
                        match_type = "PVP_MATCH"
                    else:
                        match_type = "AI_MATCH"
                
        elif program_state == "SYMBOL_CHOICE":

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                click = menu_handler.handle_button_click(event.pos, program_state)
                if click == "X" or click == "O":
                    if click == "X":
                        game_handler.start_game("X", "O")
                    else:
                        game_handler.start_game("O", "X")
                    program_state = "GAME"


        elif program_state == "GAME":

            if match_type == "PVP_MATCH":
                if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                    row, col = grid_handler.get_cell_from_pos(event.pos)
                    if row is not None and col is not None:
                        move = game_handler.make_move(row, col)
                        if move != "INVALID_MOVE":
                            situation = game_handler.check_win()
                            if "WIN" in situation or situation == "DRAW":
                                program_state = "END"

            # AI_MATCH
            else:
                pass

        elif program_state == "END":

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if menu_handler.handle_button_click(event.pos, program_state) == "BACK_TO_MENU":
                    program_state = "MENU"

    # 2 screen drawing =============================================

    if program_state == "MENU":

        menu_handler.draw_start_menu(screen)

    elif program_state == "SYMBOL_CHOICE":

        menu_handler.draw_symbol_choice_menu(screen)

    elif program_state == "GAME":

        grid_handler.draw_grid(screen, game_handler.grid)

    elif program_state == "END":

        menu_handler.draw_end_menu(screen, situation)

    pg.display.flip()
    clock.tick(60)

# automatically closes the display
pg.quit()