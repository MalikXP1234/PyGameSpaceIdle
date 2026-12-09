import pygame

class Account_Page:
    def __init__(self):

        # initliase the nessessary value for the page
        self.title_font = pygame.font.SysFont(None, 64)
        self.card_font = pygame.font.SysFont(None, 36)
        self.cx = 585
        self.save_rect = pygame.Rect(self.cx - 150, 510, 300, 50)
        self.logout_rect = pygame.Rect(self.cx - 150, 580, 300, 50)
        self.account_msg = ""
        self.account_msg_timer = 0

        pass

    # display the rect and other infomation onto the screen
    def draw_page(self, screen, game):

        # creates the title with a nice background
        title = self.title_font.render("Account", True, (235, 240, 255))
        title_rect = title.get_rect(center=(self.cx, 100))
        pygame.draw.rect(screen, (12, 16, 38), title_rect.inflate(40, 20), border_radius=10)

        screen.blit(title, title_rect)
    
        account_panel = pygame.Rect(self.cx - 220, 160, 440, 300)
        pygame.draw.rect(screen, (30, 35, 80), account_panel, border_radius=12)

        details = [
            "Player: Guest",
            f"Currency: {int(game.curency)}",
            f"Per second: {game.idle_rate:.1f}",
            f"Per click: {game.currency_per_click}",
                ]

        # Goes over everyline and creates a simple panel image of infomation
        for i, line in enumerate(details):
            label = self.card_font.render(line, True, (255, 255, 255))
            screen.blit(label, (account_panel.x + 40, account_panel.y + 50 + i * 55))

        # Draws the rect so the player is able to save or logout
        for rect, text in ((self.save_rect, "Save Progress"), (self.logout_rect, "Log Out")):
            pygame.draw.rect(screen, (70, 70, 200), rect, border_radius=8)

            label = self.card_font.render(text, True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=rect.center))

        if self.account_msg_timer > 0:
            msg = self.card_font.render(self.account_msg, True, (230, 180, 60))
            screen.blit(msg, msg.get_rect(center=(self.cx, 660)))

            banner = pygame.Rect(self.cx - 400, 710, 800, 50)
            pygame.draw.rect(screen, (90, 70, 20), banner, border_radius=8)

            note = self.card_font.render("Work in progress: accounts are not part of this demo", True, (255, 230, 150))
            screen.blit(note, note.get_rect(center=banner.center))

        pass

    def handle_click(self, pos, game): # handles the account click however there is no function as this is a demo. the full game would have this

        if self.save_rect.collidepoint(pos) or self.logout_rect.collidepoint(pos):
            self.account_msg = "Saving and login are work in progress"
            self.account_msg_timer = 3

        pass

    def update(self, dt, game):

        if self.account_msg_timer > 0:
            self.account_msg_timer -= dt

        pass
