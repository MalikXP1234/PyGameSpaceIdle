import pygame

# function is used to easily create the rect boxes needed for the upgrade
def draw_upgrade_card(screen, rect, name, level, cost, can_afford, font):

    colour = (60, 70, 160) if can_afford else (30, 35, 80)
    pygame.draw.rect(screen, colour, rect)

    text = font.render(f"{name}  Lv {level}  Cost: {cost}", True, (255, 255, 255))
    screen.blit(text, (rect.x + 15, rect.centery - text.get_height() // 2))

class Shop_Page:
    def __init__(self):

        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 36)
        self.cx = 585   

        self.cards = []

        # creates the rect boxes and adds them to the card list
        for i in range(8):

            row, col = divmod(i, 2)
            x = 40 + col * 560
            y = 180 + row * 160

            self.cards.append(pygame.Rect(x, y, 530, 140))

        pass

    def draw_page(self, screen, game):
                              
        # creates the title with a nice background
        title = self.title_font.render("Shop", True, (235, 240, 255))
        title_rect = title.get_rect(center=(self.cx, 100))
        pygame.draw.rect(screen, (12, 16, 38), title_rect.inflate(40, 20), border_radius=10)
        
        screen.blit(title, title_rect)

        # this draws and displays the card rect and its infomation using the upgrade's list
        for rect, up in zip(self.cards, game.upgrades):

            cost = game.upgrade_function(up)

            draw_upgrade_card(screen, rect, up["name"], up["level"], cost,
            game.curency >= cost, game.card_font)

        pass

        # Handles the click interaction when the player presses the upgrade button
    def handle_click(self, pos, game):
       
        for i, rect in enumerate(self.cards[:len(game.upgrades)]):

            if rect.collidepoint(pos):

                # uses the function in main and checks if the player can buy the upgrade
                game.try_buy(i)
        
        pass
