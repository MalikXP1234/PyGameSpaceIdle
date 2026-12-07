import pygame

class statistics_Page:
    def __init__(self):
        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 32)
        self.stat_font = pygame.font.SysFont(None, 48)
        self.cx = 585
        self.stats = []
        self.stat_cells = []

        for i in range(6):
            row, col = divmod(i, 3)
            self.stat_cells.append(pygame.Rect(40 + col * 375, 200 + row * 200, 350, 170))

    def draw_page(self, screen, game):


        screen.fill((10, 10, 30))

        # Draw the settings text
        title = self.title_font.render("Statistics", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(self.cx, 100)))

        mins, secs = divmod(int(game.time_played), 60)

        self.stats = [
                        ("Total clicks", game.total_clicks),
                        ("Total earned", int(game.total_earned)),
                        ("Upgrades bought", game.upgrades_bought),
                        ("Per second", f"{game.idle_rate:.1f}"),
                        ("Per click", game.currency_per_click),
                        ("Time played", f"{mins}m {secs}s"),
                        ]


        for rect, (label, value) in zip(self.stat_cells, self.stats):
            pygame.draw.rect(screen, (30, 35, 80), rect, border_radius=10)
            pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)
            name = self.card_font.render(label, True, (150, 158, 180))
            screen.blit(name, name.get_rect(midtop=(rect.centerx, rect.y + 20)))
            number = self.stat_font.render(str(value), True, (255, 255, 255))
            screen.blit(number, number.get_rect(center=(rect.centerx, rect.centery + 20)))


        pass