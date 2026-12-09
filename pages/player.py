
import pygame
import math

class Player_Page:
    def __init__(self):

        self.center = (570, 510)
        self.radius = 150

        self.cx = 585   

        self.bar_font = pygame.font.SysFont(None, 44)
        self.title_font = pygame.font.SysFont(None, 64)
        self.currency_font = pygame.font.SysFont(None, 43)

        img = pygame.image.load("assets/planet.png").convert_alpha()
        self.planet_img = pygame.transform.smoothscale(img, (self.radius * 2, self.radius * 2))

        pass

    def draw_page(self, screen, game):

    
        # creates the title with a nice background
        title = self.title_font.render("BEYOND EARTH", True, (235, 240, 255))
        title_rect = title.get_rect(center=(self.cx, 100))
        pygame.draw.rect(screen, (12, 16, 38), title_rect.inflate(40, 20), border_radius=10)

        screen.blit(title, title_rect)

        # displas the image and rect needed for the image
        planet_rect = self.planet_img.get_rect(center=self.center)
        screen.blit(self.planet_img, planet_rect)

        # displays the main currency value with a background
        score = self.currency_font.render(f"Score: {int(game.curency)}", True, (235, 240, 255))
        score_y = (title_rect.bottom + planet_rect.top) // 2
        score_rect = score.get_rect(center=(self.cx, score_y))

        pygame.draw.rect(screen, (12, 16, 38), score_rect.inflate(40, 16), border_radius=10)
        screen.blit(score, score_rect)

        #displays the idle rate with a background
        rate = self.bar_font.render(f"Per second: {game.idle_rate:.1f}", True, (170, 180, 210))
        rate_rect = rate.get_rect(center=(self.cx, planet_rect.bottom + 70))
        
        pygame.draw.rect(screen, (12, 16, 38), rate_rect.inflate(40, 16), border_radius=10)
        screen.blit(rate, rate_rect)
    
        pass

        # Handles the main click function to add the value to the currency when pressed
    def handle_click(self, pos, game):
        mx, my = pos
        
        if math.hypot(mx - self.center[0], my - self.center[1]) <= self.radius:
            game.curency += game.currency_per_click
            game.total_clicks += 1
            game.total_earned += game.currency_per_click

