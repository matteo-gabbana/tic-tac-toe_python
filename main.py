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

turn = 1

menu_handler = MenuHandler(screen)
grid_handler = GridHandler(screen)
game_handler = GameHandler(grid)

# MENU, PVP-GAME, AI-GAME, END
program_state = "GAME"

while running:

    # 1 event management =============================================

    for event in pg.event.get():
        
        if event.type == pg.QUIT:
            running = False

        elif program_state == "MENU":
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                click = menu_handler.handle_button_click(event.pos, program_state)
                if click == "PVP":
                    program_state = "PVP_GAME"
                elif click == "AI":
                    program_state = "AI_GAME"
                

        elif "GAME" in program_state:

            if program_state == "PVP_GAME":
                pass

            # AI_GAME
            else:
                pass

        elif program_state == "END":
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if menu_handler.handle_button_click(event.pos, program_state) == "BACK_TO_MENU":
                    program_state = "MENU"

    # 2 screen drawing =============================================

    if program_state == "MENU":

        menu_handler.draw_start_menu(screen)

    elif "GAME" in program_state:

        grid_handler.draw_grid(screen, grid)

    elif program_state == "END":

        menu_handler.draw_end_menu(screen)

    # 3 game logic =============================================

    if program_state == "GAME":
        pass


    pg.display.flip()
    clock.tick(60)

# automatically closes the display
pg.quit()