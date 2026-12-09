import pygame


# Makes sure that the text is wrapped nicely for display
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

        # Used infomation from online to give the player some nice facts about space
        self.facts = ["The hottest planet in our solar system is Venus! Due to gasses in its atmosphere which creates a “Greenhouse Effect”", 
                      "Our solar system is 4.57 billion years old and in about 7.5 billion years, the suns's expanding surface will swallow up and engulf the Earth!!",
                      "Footprints left on the Moon won’t disappear, as there is no wind on the planet",
                      "did you know that Pluto is smaller than the United States!",
                      "A day on Pluto lasts for 153.6 hours",
                      "We know more about Mars and our Moon than we do about our oceans, thats quite scary right??",
                      "The first-ever black hole photographed is 3 million times the size of Earth",
                      "On Venus, it snows metal and rains sulfuric acid. Worst winter season ever!",
                      "Saturn is the only planet that could float in water. Due to being a gas planet",
                      "The Earth weighs about 81 times more than the Moon",
                      "“NASA” stands for the National Aeronautics and Space Administration. Not many people know this"
                      ]   
        
        self.index = 0

        self.counter_box_rect = pygame.Rect(285, 150, 600, 80)
        self.main_text_rect = pygame.Rect(135, 260, 900, 340)
        self.left_rect_arrow = pygame.Rect(385, 640, 180, 80)
        self.right_rect_arrow = pygame.Rect(605, 640, 180, 80)

    def handle_click(self, pos, game):

        # Changes the fun fact based on increasing or decreasing the count
        if self.left_rect_arrow.collidepoint(pos):
            self.index = (self.index - 1) % len(self.facts)

        elif self.right_rect_arrow.collidepoint(pos):
            self.index = (self.index + 1) % len(self.facts)

    def draw_page(self, screen, game):

        # Draws all of the items onto the screen using a for loop. Makes the code alot more neater
        for rect in (self.counter_box_rect, self.main_text_rect, self.left_rect_arrow, self.right_rect_arrow):
            pygame.draw.rect(screen, (30, 35, 80), rect, border_radius=10)
            pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)

        # Depends on the fact list, the amount of facts will increase as the counter increases
        count = self.body_font.render(f"Fun fact {self.index + 1} of {len(self.facts)}", True, (255, 255, 255))
        screen.blit(count, count.get_rect(center=self.counter_box_rect.center))

        # wraps the line to make sure that the text doesnt go out of the box area
        lines = wrap(self.facts[self.index], self.body_font, self.main_text_rect.width - 60)

        #displays the text after being wrapped
        for i, line in enumerate(lines):
            text = self.body_font.render(line, True, (255, 255, 255))
            screen.blit(text, (self.main_text_rect.x + 30, self.main_text_rect.y + 30 + i * 50))

        # Creates the right and left arrow key to switch facts
        for rect, symbol in ((self.left_rect_arrow, "<"), (self.right_rect_arrow, ">")):
            arrow = self.title_font.render(symbol, True, (255, 255, 255))
            screen.blit(arrow, arrow.get_rect(center=rect.center))