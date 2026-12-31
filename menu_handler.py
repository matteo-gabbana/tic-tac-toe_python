import pygame as pg

import config

class MenuHandler:

    def __init__(self, screen):

        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()

        self.main_title_font = config.MAIN_TITLE_FONT
        self.main_title_color = config.MAIN_TITLE_COLOR

        button_font = config.BUTTON_FONT
        button_text_color = config.BUTTON_TEXT_COLOR

        self.win_message_font = config.WIN_MESSAGE_FONT
        self.win_message_text_color = config.WIN_MESSAGE_TEXT_COLOR

        self.draw_message_font = config.DRAW_MESSAGE_FONT
        self.draw_message_text_color = config.DRAW_MESSAGE_TEXT_COLOR

        base_button = pg.Rect(0, 0, 350, 110)

        self.menu_background_color = config.MENU_BACKGROUND_COLOR
        self.button_color = config.BUTTON_COLOR

        # pvp mode button
        self.pvp_button = base_button.copy()
        self.pvp_button.center = (self.screen_width / 2, ((self.screen_height / 3) * 2) - (base_button.height / 2))
        self.pvp_surface = button_font.render("Play vs FRIEND", True, button_text_color)
        self.pvp_rect = self.pvp_surface.get_rect(center = self.pvp_button.center)

        # ai mode button
        self.ai_button = base_button.copy()
        self.ai_button.center = (self.screen_width / 2, ((self.screen_height / 3) * 2) + base_button.height)
        self.ai_surface = button_font.render("Play vs AI", True, button_text_color)
        self.ai_rect = self.ai_surface.get_rect(center = self.ai_button.center)

        # back to menu button
        self.btm_button = base_button.copy()
        self.btm_button.center = (self.screen_width / 2, ((self.screen_height / 3) * 2) + base_button.height)
        self.btm_surface = button_font.render("Go back to main menu", True, button_text_color)
        self.btm_rect = self.btm_surface.get_rect(center = self.btm_button.center)

        # choose "x" button
        self.choose_x_button = base_button.copy()
        self.choose_x_button.center = (self.screen_width / 2, (self.screen_height / 2) - (base_button.height / 1.5))
        self.choose_x_surface = button_font.render("Player1 uses X", True, button_text_color)
        self.choose_x_rect = self.choose_x_surface.get_rect(center = self.choose_x_button.center)

        # choose "o" button
        self.choose_o_button = base_button.copy()
        self.choose_o_button.center = (self.screen_width / 2, (self.screen_height / 2) + (base_button.height / 1.5))
        self.choose_o_surface = button_font.render("Player1 uses O", True, button_text_color)
        self.choose_o_rect = self.choose_o_surface.get_rect(center = self.choose_o_button.center)

        symbol_size = config.SYMBOL_SIZE
        x_raw = pg.image.load("assets/x.png").convert_alpha()
        o_raw = pg.image.load("assets/o.png").convert_alpha()
        self.x_image = pg.transform.smoothscale(x_raw, symbol_size)
        self.o_image = pg.transform.smoothscale(o_raw, symbol_size)

    def draw_start_menu(self, screen):

        screen.fill(self.menu_background_color)

        text_surf = self.main_title_font.render("TIC - TAC - TOE", True, self.main_title_color)
        text_rect = text_surf.get_rect(center = (self.screen_width // 2, (self.screen_height // 2) - (self.screen_height // 3)))
        screen.blit(text_surf, text_rect)

        x_img_rect = self.x_image.get_rect(center = (self.screen_width / 2 - (self.screen_width / 12), self.screen_height / 2 - (self.screen_height / 5.5)))
        screen.blit(self.x_image, x_img_rect)
        o_img_rect = self.o_image.get_rect(center = (self.screen_width / 2 + (self.screen_width / 12), self.screen_height / 2 - (self.screen_height / 5.5)))
        screen.blit(self.o_image, o_img_rect)

        pg.draw.rect(screen, self.button_color, self.pvp_button)
        screen.blit(self.pvp_surface, self.pvp_rect)
        pg.draw.rect(screen, self.button_color, self.ai_button)
        screen.blit(self.ai_surface, self.ai_rect)

    def draw_symbol_choice_menu(self, screen):
    
        screen.fill(self.menu_background_color)

        pg.draw.rect(screen, self.button_color, self.choose_x_button)
        screen.blit(self.choose_x_surface, self.choose_x_rect)
        pg.draw.rect(screen, self.button_color, self.choose_o_button)
        screen.blit(self.choose_o_surface, self.choose_o_rect)

    def draw_end_menu(self, screen, situation, match_type):

        screen.fill(self.menu_background_color)

        text_surf = ""
        if situation == "PLAYER_1_WIN":
            text_surf = self.win_message_font.render("Player 1 Wins!!!", True, self.win_message_text_color)
        elif situation == "PLAYER_2_WIN":
            if match_type == "PVP_MATCH":
                text_surf = self.win_message_font.render("Player 2 Wins!!!", True, self.win_message_text_color)
            else:
                text_surf = self.win_message_font.render("AI Wins!!!", True, self.win_message_text_color)
        else:
            text_surf = self.draw_message_font.render("Draw...", True, self.draw_message_text_color)
        text_rect = text_surf.get_rect(center = (self.screen_width // 2, self.screen_height // 2))
        screen.blit(text_surf, text_rect)

        pg.draw.rect(screen, self.button_color, self.btm_button)
        screen.blit(self.btm_surface, self.btm_rect)
        
    def handle_button_click(self, click_pos, program_state):

        if program_state == "MENU":
            if self.pvp_button.collidepoint(click_pos):
                return "PVP_MATCH"
            if self.ai_button.collidepoint(click_pos):
                return "AI_MATCH"

        elif program_state == "SYMBOL_CHOICE":
            if self.choose_x_button.collidepoint(click_pos):
                return "X"
            if self.choose_o_button.collidepoint(click_pos):
                return "O"
            
        elif program_state == "END":
            if self.btm_button.collidepoint(click_pos):
                return "BACK_TO_MENU"

        return "EMPTY_CLICK"