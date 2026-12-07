import pygame

class Setting_Page:
    def __init__(self):
        self.title_font = pygame.font.SysFont(None, 64)
        self.confirm_reset = False
        self.card_font = pygame.font.SysFont(None, 36)
        self.reset_rect = pygame.Rect(40, 200, 400, 80)
        self.yes_rect = pygame.Rect(40, 320, 190, 80)
        self.no_rect = pygame.Rect(250, 320, 190, 80)

        pass

    def draw_page(self, screen, game):

        screen.fill((10, 10, 30))
                
        # Draw the settings text
        setting_text = self.title_font.render("Settings", True, (255, 255, 255))
        screen.blit(setting_text, (600 - setting_text.get_width() // 2, 80))           
        
        if not self.confirm_reset:
            pygame.draw.rect(screen, (30, 35, 80), self.reset_rect, border_radius=10)
            pygame.draw.rect(screen, (90, 100, 200), self.reset_rect, width=2, border_radius=10)
            label = self.card_font.render("Reset progress", True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=self.reset_rect.center))
        else:
            ask = self.card_font.render("Are you sure? This can't be undone.", True, (255, 255, 255))
            screen.blit(ask, (40, 250))
            for rect, text in ((self.yes_rect, "Yes, reset"), (self.no_rect, "Cancel")):
                pygame.draw.rect(screen, (30, 35, 80), rect, border_radius=10)
                pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)
                label = self.card_font.render(text, True, (255, 255, 255))
                screen.blit(label, label.get_rect(center=rect.center))

        pass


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