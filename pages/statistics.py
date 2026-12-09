import pygame

class statistics_Page:
    def __init__(self):

        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 32)
        self.stat_font = pygame.font.SysFont(None, 48)
        self.cx = 585

        self.stats = []
        self.stat_cells = []

         # creates the 6 rect boxes for displaying and gets added to the cell list
        for i in range(6):
            row, col = divmod(i, 3)
            self.stat_cells.append(pygame.Rect(40 + col * 375, 200 + row * 200, 350, 170))

    def draw_page(self, screen, game):
        
        # creates the title with a nice background
        title = self.title_font.render("Statistics", True, (235, 240, 255))
        title_rect = title.get_rect(center=(self.cx, 100))
        pygame.draw.rect(screen, (12, 16, 38), title_rect.inflate(40, 20), border_radius=10)
        
        screen.blit(title, title_rect)

        mins, secs = divmod(int(game.time_played), 60)

         # Uses the main game's variables 
        self.stats = [
                        ("Time played", f"{mins}m {secs}s"),
                        ("Total clicks", game.total_clicks),
                        ("Total earned", int(game.total_earned)),
                        ("Per second", f"{game.idle_rate:.1f}"),
                        ("Per click", game.currency_per_click),
                        ("Upgrades bought", game.upgrades_bought),
                        ]

          # Displays the stats value onto the screen
        for rect, (label, value) in zip(self.stat_cells, self.stats):

            pygame.draw.rect(screen, (30, 35, 80), rect, border_radius=10)
            pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)

            name = self.card_font.render(label, True, (150, 158, 180))
            screen.blit(name, name.get_rect(midtop=(rect.centerx, rect.y + 20)))

            number = self.stat_font.render(str(value), True, (255, 255, 255))
            screen.blit(number, number.get_rect(center=(rect.centerx, rect.centery + 20)))


        pass