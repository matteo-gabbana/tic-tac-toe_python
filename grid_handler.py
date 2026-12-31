from dataclasses import dataclass
import pygame as pg

import config

@dataclass
class Line:
    start_pos: pg.Vector2
    end_pos: pg.Vector2

class GridHandler:

    def __init__(self, screen):

        width = screen.get_width()
        height = screen.get_height()
        top_padding = config.TOP_GRID_PADDING
        bottom_padding = config.BOTTOM_GRID_PADDING
        left_padding = config.LEFT_GRID_PADDING
        right_padding = config.RIGHT_GRID_PADDING

        self.grid_line_color = config.GRID_LINE_COLOR
        self.grid_line_width = config.GRID_LINE_WIDTH
        self.grid_background_color = config.GRID_BACKGROUND_COLOR

        self.grid_lines = [
            # first vertical line
            Line(pg.Vector2(width / 3, top_padding), pg.Vector2(width / 3, height - bottom_padding)),
            # second vertical line
            Line(pg.Vector2((width / 3) * 2, top_padding), pg.Vector2((width / 3) * 2, height - bottom_padding)),
            # first horizontal line
            Line(pg.Vector2(left_padding, height / 3), pg.Vector2(width - right_padding, height / 3)),
            # second horizontal line
            Line(pg.Vector2(left_padding, (height / 3) * 2), pg.Vector2(width - right_padding, (height / 3) * 2))
        ]

    def draw_grid(self, screen, grid):

        screen.fill(self.grid_background_color)

        for grid_line in self.grid_lines:
            pg.draw.line(screen, self.grid_line_color, grid_line.start_pos, grid_line.end_pos, self.grid_line_width)