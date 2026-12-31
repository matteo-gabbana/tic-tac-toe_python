from dataclasses import dataclass
import pygame as pg

import config

@dataclass
class Line:
    start_pos: pg.Vector2
    end_pos: pg.Vector2

class GridHandler:

    def __init__(self, screen):

        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()

        left_screen_padding = config.LEFT_SCREEN_PADDING
        right_screen_padding = config.RIGHT_SCREEN_PADDING

        left_grid_padding = config.LEFT_GRID_PADDING
        right_grid_padding = config.RIGHT_GRID_PADDING
        top_grid_padding = config.TOP_GRID_PADDING
        bottom_grid_padding = config.BOTTOM_GRID_PADDING

        top_ui_padding = config.TOP_UI_PADDING

        grid_area_width = self.screen_width - left_screen_padding - right_screen_padding - left_grid_padding - right_grid_padding
        grid_area_height = self.screen_height - top_ui_padding - top_grid_padding - bottom_grid_padding

        self.grid_line_color = config.GRID_LINE_COLOR
        self.grid_line_width = config.GRID_LINE_WIDTH
        self.grid_background_color = config.GRID_BACKGROUND_COLOR

        self.cell_width = config.CELL_WIDTH
        self.cell_height = config.CELL_HEIGHT

        self.grid_origin_x = left_screen_padding + left_grid_padding
        self.grid_origin_y = top_ui_padding + top_grid_padding

        self.grid_lines = [
            # first vertical line
            Line(pg.Vector2(left_screen_padding + left_grid_padding + (grid_area_width / 3), 
                            top_ui_padding + top_grid_padding), 
                pg.Vector2(left_screen_padding + left_grid_padding + (grid_area_width / 3), 
                           self.screen_height - bottom_grid_padding)),
            # second vertical line
            Line(pg.Vector2(self.screen_width - right_screen_padding - right_grid_padding - (grid_area_width / 3), 
                            top_ui_padding + top_grid_padding), 
                pg.Vector2(self.screen_width - right_screen_padding - right_grid_padding - (grid_area_width / 3),
                           self.screen_height - bottom_grid_padding)),
            # first horizontal line
            Line(pg.Vector2(left_screen_padding + left_grid_padding,
                            top_ui_padding + top_grid_padding + (grid_area_height / 3)), 
                pg.Vector2(self.screen_width - right_screen_padding - right_grid_padding,
                            top_ui_padding + top_grid_padding + (grid_area_height / 3))),
            # second horizontal line
            Line(pg.Vector2(left_screen_padding + left_grid_padding,
                            self.screen_height - bottom_grid_padding - (grid_area_height / 3)), 
                pg.Vector2(self.screen_width - right_screen_padding - right_grid_padding,
                           self.screen_height - bottom_grid_padding - (grid_area_height / 3)))
        ]

        symbol_size = config.SYMBOL_SIZE
        x_raw = pg.image.load("assets/x.png").convert_alpha()
        o_raw = pg.image.load("assets/o.png").convert_alpha()
        self.x_image = pg.transform.smoothscale(x_raw, symbol_size)
        self.o_image = pg.transform.smoothscale(o_raw, symbol_size)

        self.turn_ui_font = config.TURN_UI_FONT
        self.turn_ui_text_color = config.TURN_UI_COLOR

    def draw_grid(self, screen, grid, turn):

        screen.fill(self.grid_background_color)

        # draw grid lines
        for grid_line in self.grid_lines:
            pg.draw.line(screen, self.grid_line_color, grid_line.start_pos, grid_line.end_pos, self.grid_line_width)

        # draw plays
        for row in range(3):
            for col in range(3):
                symbol = grid[row][col]
                if symbol is not None:
                    center_x = self.grid_origin_x + (col * self.cell_width) + self.cell_width // 2
                    center_y = self.grid_origin_y + (row * self.cell_height) + self.cell_height // 2
                    if symbol == "X":
                        img = self.x_image
                    else:
                        img = self.o_image
                    img_rect = img.get_rect(center = (center_x, center_y))
                    screen.blit(img, img_rect)

        text_surf = ""
        if turn % 2 != 0:
            text_surf = self.turn_ui_font.render("Player 1 turn:", True, self.turn_ui_text_color)
        else:
            text_surf = self.turn_ui_font.render("Player 2 turn:", True, self.turn_ui_text_color)
        text_rect = text_surf.get_rect(center = (self.screen_width // 2, (self.screen_height // 2) - (self.screen_height // 2.5)))
        screen.blit(text_surf, text_rect)

    def get_cell_from_pos(self, click_pos):

        click_x, click_y = click_pos
        row = (click_y - self.grid_origin_y) // self.cell_height
        col = (click_x - self.grid_origin_x) // self.cell_width

        if (0 <= row <= 2 and 0 <= col <= 2):
            return int(row), int(col)

        return None, None