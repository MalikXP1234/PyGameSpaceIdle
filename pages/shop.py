import pygame

def draw_upgrade_card(screen, rect, name, level, cost, can_afford, font):
    colour = (60, 70, 160) if can_afford else (30, 35, 80)
    pygame.draw.rect(screen, colour, rect)
    text = font.render(f"{name}  Lv {level}  Cost: {cost}", True, (255, 255, 255))
    screen.blit(text, (rect.x + 15, rect.centery - text.get_height() // 2))

class Shop_Page:
    def __init__(self):

        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 36)

        self.cards = []
        for i in range(8):
            row, col = divmod(i, 2)
            x = 40 + col * 560
            y = 180 + row * 160
            self.cards.append(pygame.Rect(x, y, 530, 140))

        pass

    def draw_page(self, screen, game):

        screen.fill((10, 10, 30))
                              
        upgrades_text = self.title_font.render("Upgrades", True, (255, 255, 255))
        screen.blit(upgrades_text, (600 - upgrades_text.get_width() // 2, 80))
                
        for rect, up in zip(self.cards, game.upgrades):
            cost = game.upgrade_function(up)
            draw_upgrade_card(screen, rect, up["name"], up["level"], cost,
            game.curency >= cost, game.card_font)

        pass

    def handle_click(self, pos, game):
       
        for i, rect in enumerate(self.cards[:len(game.upgrades)]):
            if rect.collidepoint(pos):

                game.try_buy(i)
        
        pass
