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

program_state = "GAME"

while running:

    # 1 event management

    for event in pg.event.get():
        
        if event.type == pg.QUIT:
            running = False

        if program_state == "MENU":
            pass

        if program_state == "GAME":
            pass

    # 2 screen drawing

    if program_state == "MENU":

        menu_handler.draw_start_menu(screen)

    elif program_state == "GAME":

        grid_handler.draw_grid(screen, grid)

    pg.display.flip()
    clock.tick(60)

# automatically closes the display
pg.quit()