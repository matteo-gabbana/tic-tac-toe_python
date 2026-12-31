import pygame as pg

import config

class MenuHandler:

    def __init__(self, screen):

        width = screen.get_width()
        height = screen.get_height()

        button_font = config.BUTTON_FONT
        win_message_font = config.WIN_MESSAGE_FONT
        button_text_color = config.BUTTON_TEXT_COLOR
        win_message_text_color = config.WIN_MESSAGE_TEXT_COLOR

        base_button = pg.Rect(0, 0, 350, 110)

        self.menu_background_color = config.MENU_BACKGROUND_COLOR
        self.button_color = config.BUTTON_COLOR

        self.pvp_button = base_button.copy()
        self.pvp_button.center = (width / 2, ((height / 3) * 2) - (base_button.height / 2))
        self.pvp_surface = button_font.render("You vs FRIEND", True, button_text_color)
        self.pvp_rect = self.pvp_surface.get_rect(center = self.pvp_button.center)

        self.ai_button = base_button.copy()
        self.ai_button.center = (width / 2, ((height / 3) * 2) + base_button.height)
        self.ai_surface = button_font.render("You vs AI", True, button_text_color)
        self.ai_rect = self.ai_surface.get_rect(center = self.ai_button.center)

        # back to menu button
        self.btm_button = base_button.copy()
        self.btm_button.center = (width / 2, ((height / 3) * 2) + base_button.height)
        self.btm_surface = button_font.render("Go back to main menu", True, button_text_color)
        self.btm_rect = self.btm_surface.get_rect(center = self.btm_button.center)

    def draw_start_menu(self, screen):

        screen.fill(self.menu_background_color)

        pg.draw.rect(screen, self.button_color, self.pvp_button)
        screen.blit(self.pvp_surface, self.pvp_rect)
        pg.draw.rect(screen, self.button_color, self.ai_button)
        screen.blit(self.ai_surface, self.ai_rect)

    def draw_end_menu(self, screen):

        screen.fill(self.menu_background_color)

        pg.draw.rect(screen, self.button_color, self.btm_button)
        screen.blit(self.btm_surface, self.btm_rect)

    def handle_button_click(self, click_pos, program_state):

        if program_state == "MENU":
            if self.pvp_button.collidepoint(click_pos):
                return "PVP"
            if self.ai_button.collidepoint(click_pos):
                return "AI"
        elif program_state == "END":
            if self.btm_button.collidepoint(click_pos):
                return "BACK_TO_MENU"

        return "EMPTY_CLICK"