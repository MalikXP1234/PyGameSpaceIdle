import pygame

class Milestone_Page:
    def __init__(self):
        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 32)
        self.milestone_cells = []

        self.cx = 585   

        for row in range(7):
            for col in range(2):
                self.milestone_cells.append(pygame.Rect(40 + col * 560, 170 + row * 92, 530, 80))
        pass

    def draw_page(self, screen, game):

        # creates the title with a nice background
        title = self.title_font.render("Milestones", True, (235, 240, 255))
        title_rect = title.get_rect(center=(self.cx, 100))
        pygame.draw.rect(screen, (12, 16, 38), title_rect.inflate(40, 20), border_radius=10)
   
        screen.blit(title, title_rect)

        # draws and loops the milestone data onto the page
        for i, rect in enumerate(self.milestone_cells):
            
            upgrade = game.upgrades[i // 2]      
            milestone = game.milestones[i % 2]   

            # Checks the upgrade level based on the milestone's requirements
            unlocked = upgrade["level"] >= milestone["level"]
            colour = (60, 70, 160) if unlocked else (30, 35, 80)

            pygame.draw.rect(screen, colour, rect)

            # Changes the colour if the user has unlocked the milestone
            text_colour = (255, 255, 255) if unlocked else (150, 158, 180)
            text = self.card_font.render(f"{upgrade['name']}  Lv {milestone['level']}  x{milestone['reward']}", True, text_colour)

            screen.blit(text, (rect.x + 15, rect.centery - text.get_height() // 2))

        pass