import pygame

class Milestone_Page:
    def __init__(self):
        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 32)
        self.milestone_cells = []

        for row in range(7):
            for col in range(2):
                self.milestone_cells.append(pygame.Rect(40 + col * 560, 170 + row * 92, 530, 80))

    
        pass

    def draw_page(self, screen, game):

        screen.fill((10, 10, 30))
                
        # Draw the settings text
        achievements_text = self.title_font.render("Milestones", True, (255, 255, 255))
        screen.blit(achievements_text, (600 - achievements_text.get_width() // 2, 80))
        
        for i, rect in enumerate(self.milestone_cells):
            up = game.upgrades[i // 2]      # row number picks the upgrade
            m = game.milestones[i % 2]           # column picks the milestone
            unlocked = up["level"] >= m["level"]
            colour = (60, 70, 160) if unlocked else (30, 35, 80)
            pygame.draw.rect(screen, colour, rect)
            text_colour = (255, 255, 255) if unlocked else (150, 158, 180)
            text = self.card_font.render(f"{up['name']}  Lv {m['level']}  x{m['reward']}", True, text_colour)
            screen.blit(text, (rect.x + 15, rect.centery - text.get_height() // 2))

        pass