import pygame as pg

import config

class MenuHandler:

    def __init__(self, screen):

        width = screen.get_width()
        height = screen.get_height()

        base_button = pg.Rect(0, 0, 350, 110)

        self.pvp_button = base_button.copy()
        self.pvp_button.center = (width / 2, ((height / 3) * 2) - (base_button.height / 2))
        self.pvp_surface = config.FONT.render("You vs FRIEND", True, "red")
        self.pvp_rect = self.pvp_surface.get_rect(center = self.pvp_button.center)

        self.ai_button = base_button.copy()
        self.ai_button.center = (width / 2, ((height / 3) * 2) + base_button.height)
        self.ai_surface = config.FONT.render("You vs AI", True, "red")
        self.ai_rect = self.ai_surface.get_rect(center = self.ai_button.center)

        self.menu_background_color = config.MENU_BACKGROUND_COLOR

    def draw_start_menu(self, screen):

        screen.fill(self.menu_background_color)

        pg.draw.rect(screen, "gray", self.pvp_button)
        screen.blit(self.pvp_surface, self.pvp_rect)
        pg.draw.rect(screen, "gray", self.ai_button)
        screen.blit(self.ai_surface, self.ai_rect)

    def draw_end_menu(screen):
        pass

    def handle_gamemode_selection(self, event):
        pass