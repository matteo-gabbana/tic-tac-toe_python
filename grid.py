import pygame as pg

import config

def draw_grid(screen):
    line_start_point = pg.Vector2(config.LEFT_GRID_PADDING + config.TOP_GRID_PADDING, 
                                  config.LEFT_GRID_PADDING + config.BOTTOM_GRID_PADDING)