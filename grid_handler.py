from dataclasses import dataclass
import pygame as pg

import config

@dataclass
class Line:
    start_pos: pg.Vector2
    end_pos: pg.Vector2

class GridHandler:

    def __init__(self, screen):

        screen_width = screen.get_width()
        screen_height = screen.get_height()

        left_screen_padding = config.LEFT_SCREEN_PADDING
        right_screen_padding = config.RIGHT_SCREEN_PADDING

        left_grid_padding = config.LEFT_GRID_PADDING
        right_grid_padding = config.RIGHT_GRID_PADDING
        top_grid_padding = config.TOP_GRID_PADDING
        bottom_grid_padding = config.BOTTOM_GRID_PADDING

        top_ui_padding = config.TOP_UI_PADDING

        grid_area_width = screen_width - left_screen_padding - right_screen_padding - left_grid_padding - right_grid_padding
        grid_area_height = screen_height - top_ui_padding - top_grid_padding - bottom_grid_padding

        self.grid_line_color = config.GRID_LINE_COLOR
        self.grid_line_width = config.GRID_LINE_WIDTH
        self.grid_background_color = config.GRID_BACKGROUND_COLOR

        self.grid_lines = [
            # first vertical line
            Line(pg.Vector2(left_screen_padding + left_grid_padding + (grid_area_width / 3), 
                            top_ui_padding + top_grid_padding), 
                pg.Vector2(left_screen_padding + left_grid_padding + (grid_area_width / 3), 
                           screen_height - bottom_grid_padding)),
            # second vertical line
            Line(pg.Vector2(screen_width - right_screen_padding - right_grid_padding - (grid_area_width / 3), 
                            top_ui_padding + top_grid_padding), 
                pg.Vector2(screen_width - right_screen_padding - right_grid_padding - (grid_area_width / 3),
                           screen_height - bottom_grid_padding)),
            # first horizontal line
            Line(pg.Vector2(left_screen_padding + left_grid_padding,
                            top_ui_padding + top_grid_padding + (grid_area_height / 3)), 
                pg.Vector2(screen_width - right_screen_padding - right_grid_padding,
                            top_ui_padding + top_grid_padding + (grid_area_height / 3))),
            # second horizontal line
            Line(pg.Vector2(left_screen_padding + left_grid_padding,
                            screen_height - bottom_grid_padding - (grid_area_height / 3)), 
                pg.Vector2(screen_width - right_screen_padding - right_grid_padding,
                           screen_height - bottom_grid_padding - (grid_area_height / 3)))
        ]

    def draw_grid(self, screen, grid):

        screen.fill(self.grid_background_color)

        for grid_line in self.grid_lines:
            pg.draw.line(screen, self.grid_line_color, grid_line.start_pos, grid_line.end_pos, self.grid_line_width)