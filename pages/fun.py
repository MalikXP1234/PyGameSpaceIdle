import pygame

def wrap(text, font, max_width):
    lines, line = [], ""
    for word in text.split():
        test = line + word + " "
        if font.size(test)[0] <= max_width:
            line = test
        else:
            lines.append(line)
            line = word + " "
    lines.append(line)
    return lines


class Facts_Page:
    def __init__(self):
        self.title_font = pygame.font.SysFont(None, 64)
        self.body_font = pygame.font.SysFont(None, 44)
        self.facts = ["Fact one goes here", "Fact two goes here"]   # write your own
        self.index = 0

        self.top_box = pygame.Rect(285, 150, 600, 80)
        self.mid_box = pygame.Rect(135, 260, 900, 340)
        self.left_rect = pygame.Rect(385, 640, 180, 80)
        self.right_rect = pygame.Rect(605, 640, 180, 80)

    def handle_click(self, pos, game):
        if self.left_rect.collidepoint(pos):
            self.index = (self.index - 1) % len(self.facts)
        elif self.right_rect.collidepoint(pos):
            self.index = (self.index + 1) % len(self.facts)

    def update(self, dt, game):
        pass

    def draw_page(self, screen, game):

        for rect in (self.top_box, self.mid_box, self.left_rect, self.right_rect):
            pygame.draw.rect(screen, (30, 35, 80), rect, border_radius=10)
            pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)

        count = self.body_font.render(f"Fun fact {self.index + 1} of {len(self.facts)}", True, (255, 255, 255))
        screen.blit(count, count.get_rect(center=self.top_box.center))

        lines = wrap(self.facts[self.index], self.body_font, self.mid_box.width - 60)
        for i, line in enumerate(lines):
            text = self.body_font.render(line, True, (255, 255, 255))
            screen.blit(text, (self.mid_box.x + 30, self.mid_box.y + 30 + i * 50))

        for rect, symbol in ((self.left_rect, "<"), (self.right_rect, ">")):
            arrow = self.title_font.render(symbol, True, (255, 255, 255))
            screen.blit(arrow, arrow.get_rect(center=rect.center))