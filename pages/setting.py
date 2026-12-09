import pygame

class Setting_Page:
    def __init__(self):

        self.title_font = pygame.font.SysFont(None, 64)
        self.confirm_reset = False

        self.card_font = pygame.font.SysFont(None, 36)
        self.cx = 585   

        self.reset_rect = pygame.Rect(385, 200, 400, 80)
        self.sound_rect = pygame.Rect(385, 420, 400, 80)
        self.colour_rect = pygame.Rect(385, 620, 400, 80)

        self.yes_rect = pygame.Rect(400, 320, 190, 80)
        self.no_rect = pygame.Rect(600, 320, 190, 80)

        pass

    def draw_page(self, screen, game):

        # creates the title with a nice background
        title = self.title_font.render("Settings", True, (235, 240, 255))
        title_rect = title.get_rect(center=(self.cx, 100))
        pygame.draw.rect(screen, (12, 16, 38), title_rect.inflate(40, 20), border_radius=10)
      
        screen.blit(title, title_rect)

        # handles the function for the reset and creates the rect so the player can choose

        # Shows base button, when the user presses, it will pop up 2 rects
        if not self.confirm_reset:
            pygame.draw.rect(screen, (30, 35, 80), self.reset_rect, border_radius=10)
            pygame.draw.rect(screen, (90, 100, 200), self.reset_rect, width=2, border_radius=10)

            reset_progress_label = self.card_font.render("Reset progress", True, (255, 255, 255))
            screen.blit(reset_progress_label, reset_progress_label.get_rect(center=self.reset_rect.center))

        else: # if the user presses the rect

            ask = self.card_font.render("Are you sure? This can't be undone.", True, (255, 255, 255))
            screen.blit(ask, (385, 250))

            # Change the rect back to original state but reset all variables
            for rect, text in ((self.yes_rect, "Yes, reset"), (self.no_rect, "Cancel")):
                pygame.draw.rect(screen, (30, 35, 80), rect, border_radius=10)
                pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)

                label = self.card_font.render(text, True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=rect.center))

        # These buttons have no current handles yet as these are not required for the demo

        pygame.draw.rect(screen, (30, 35, 80), self.sound_rect, border_radius=10)
        pygame.draw.rect(screen, (90, 100, 200), self.sound_rect, width=2, border_radius=10)

        label = self.card_font.render("Change sounds", True, (255, 255, 255))
        screen.blit(label, label.get_rect(center=self.sound_rect.center))

        pygame.draw.rect(screen, (30, 35, 80), self.colour_rect, border_radius=10)
        pygame.draw.rect(screen, (90, 100, 200), self.colour_rect, width=2, border_radius=10)
        label = self.card_font.render("Change colours", True, (255, 255, 255))
        screen.blit(label, label.get_rect(center=self.colour_rect.center))

        pass

        # Handes the click collision and change the boolean state depending on what is being pressed
    def handle_click(self, pos, game):

        if not self.confirm_reset:

            if self.reset_rect.collidepoint(pos):
                self.confirm_reset = True

        else:

            if self.yes_rect.collidepoint(pos):
                game.reset_progress()
                self.confirm_reset = False

            elif self.no_rect.collidepoint(pos):
                self.confirm_reset = False