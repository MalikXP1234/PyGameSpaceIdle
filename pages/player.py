
import pygame

class Player_Page:
    def __init__(self):

        self.center = (570, 510)
        self.radius = 150

        self.title_font = pygame.font.SysFont(None, 64)
        self.currency_font = pygame.font.SysFont(None, 36)

        pass

    def draw_page(self, screen, game):
        screen.fill((10, 10, 30))
        
        Title = self.title_font.render(f"BEYOND EARTH", True, (255, 255, 255))
        screen.blit(Title, (560 - Title.get_width() // 2, 80))
                
        # Draw the circle and score
        pygame.draw.circle(screen, (80, 140, 255), self.center, self.radius)
        text = self.currency_font.render(f"Score: {int(game.curency)}", True, (255, 255, 255))
        screen.blit(text, (560 - text.get_width() // 2, 240))
    
        pass

    def handle_click(self, pos, game):
        game.curency += game.currency_per_click
        game.total_clicks += 1
        game.total_earned += game.currency_per_click

