from cmath import rect
import math
from tkinter.filedialog import test
from turtle import up
import pygame
import auth
from auth import run_login, load_progress
from account import account_page

# Initialize Pygame and set up the window
pygame.init()
screen = pygame.display.set_mode((1600, 1000))
pygame.display.set_caption("Clicker")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 64)

# Create a login/signup screen and get the userna
#username = auth.run_login(screen, clock)
#if username is None:     
#    pygame.quit()
#    raise SystemExit
#pygame.display.set_caption(f"Space Idle - {username}")


# Initialize game variables
score = 0
center = (570, 510)
radius = 150
currency_per_click = 1
upgrade_idle_cost = 10
level = 1
idle_rate = 0

WIDTH, HEIGHT = 1600, 1000

SIDEBAR_W, BOTTOM_H = 430, 170

sidebar = pygame.Rect(WIDTH - SIDEBAR_W, 0, SIDEBAR_W, HEIGHT)
bottom_bar = pygame.Rect(0, HEIGHT - BOTTOM_H, sidebar.x, BOTTOM_H)



MILESTONES = [
    {"level": 10, "reward": 1.5},    # placeholders, confirm with the team
    {"level": 25, "reward": 1.25},
]



# Used to create the buttons for updates and tabs
upgrade_rect = pygame.Rect(50, 450, 200, 60)
upgrade_idle_rect = pygame.Rect(50, 600, 200, 60)

tab1_rect = pygame.Rect(1210, 200, 330, 60)
tab2_rect = pygame.Rect(1210, 300, 330, 60)
tab3_rect = pygame.Rect(1210, 400, 330, 60)

tab4_rect = pygame.Rect(1210, 500, 330, 60)
tab5_rect = pygame.Rect(1210, 600, 330, 60)
tab6_rect = pygame.Rect(1210, 700, 330, 60)

upgrade1_rect = pygame.Rect(50, 200, 40, 60)
upgrade2_rect = pygame.Rect(50, 300, 40, 60)

def draw_card(screen, rect, name, level, cost, can_afford, font):
    colour = (60, 70, 160) if can_afford else (30, 35, 80)
    pygame.draw.rect(screen, colour, rect)
    text = font.render(f"{name}  Lv {level}  Cost: {cost}", True, (255, 255, 255))
    screen.blit(text, (rect.x + 15, rect.centery - text.get_height() // 2))

def upgrade_cost(upgrade):
    return math.ceil(upgrade["base_cost"] * 1.15 ** upgrade["level"])

def upgrade_multiplier(upgrade):
    mult = 1
    for m in MILESTONES:
        if upgrade["level"] >= m["level"]:
            mult *= m["reward"]
    return mult

def upgrade_output(upgrade):
    return upgrade["level"] * upgrade["production"] * upgrade_multiplier(upgrade)

def total_production(upgrades):
    return sum(upgrade_output(up) for up in upgrades)

class Space_Idle:
    def __init__(self, name):
        
        self.name = name;
        self.curency = 0
        self.isGameOn = False
        self.tabvalue = 0

        self.currency_per_click = 1

        self.upgrade_cost = 10
        self.upgrade_idle_cost = 10

        self.idle_rate = 0

        self.cards = []
        self.card_font = pygame.font.SysFont(None, 36)

        self.notice = ""
        self.notice_timer = 0

        # constructor, once
        self.bar_font = pygame.font.SysFont(None, 44)

    

        self.milestone_cells = []
        for row in range(7):
            for col in range(2):
                self.milestone_cells.append(pygame.Rect(40 + col * 560, 170 + row * 92, 530, 80))

        self.upgrades = [
    {"name": "Coal Mining",   "base_cost": 10,  "production": 1,  "level": 0},
    {"name": "Copper Mining", "base_cost": 50,  "production": 3,  "level": 0},
    {"name": "Silver Mining", "base_cost": 150, "production": 8,  "level": 0},
    {"name": "Gold Mining",   "base_cost": 500, "production": 20, "level": 0},
    {"name": "Factory Production", "base_cost": 1500,  "production": 50,  "level": 0},  
    {"name": "Equipment Factory",  "base_cost": 5000,  "production": 150, "level": 0},   
    {"name": "Testing Factory",    "base_cost": 15000, "production": 400, "level": 0},  

]

        for i in range(8):
            row, col = divmod(i, 2)
            x = 40 + col * 560
            y = 180 + row * 160
            self.cards.append(pygame.Rect(x, y, 530, 140))

            for level in range(4):
                test = {"base_cost": 10, "level": level}


    def try_buy(self, index):
        up = self.upgrades[index]
        cost = upgrade_cost(up)
        if self.curency >= cost:
            self.curency -= cost
            up["level"] += 1
            for m in MILESTONES:
                if up["level"] == m["level"]:
                    self.notice = f"{up['name']}: x{m['reward']} milestone!"
                    self.notice_timer = 3



    def Run(self, IsGameRunning):
        self.isGameOn = IsGameRunning

        while self.isGameOn:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.isGameOn = False

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        
                        mx, my = event.pos
                        # Check if the click is inside the circle
                        if math.hypot(mx - center[0], my - center[1]) <= radius and self.tabvalue == 0:
                             self.curency += self.currency_per_click
            
                        elif tab1_rect.collidepoint(event.pos):
                            self.tabvalue = 0
            
                        elif tab2_rect.collidepoint(event.pos):
                            self.tabvalue = 1  
            
                        elif tab3_rect.collidepoint(event.pos):
                            self.tabvalue = 2    
            
                        elif tab4_rect.collidepoint(event.pos):
                            self.tabvalue = 3
            
                        elif tab5_rect.collidepoint(event.pos):
                            self.tabvalue = 4
                            
                        elif tab6_rect.collidepoint(event.pos):
                            self.tabvalue = 5 

                        elif self.tabvalue == 1:
                            for i, rect in enumerate(self.cards[:len(self.upgrades)]):
                                if rect.collidepoint(event.pos):
                                    self.try_buy(i)
                            
                    # Update the game state based on the current tab
        
            if self.tabvalue == 0:
                    
                screen.fill((10, 10, 30))

                Title = font.render(f"BEYOND EARTH", True, (255, 255, 255))
                screen.blit(Title, (560 - Title.get_width() // 2, 80))
        
                # Draw the circle and score
                pygame.draw.circle(screen, (80, 140, 255), center, radius)
                text = font.render(f"Score: {int(self.curency)}", True, (255, 255, 255))
                screen.blit(text, (560 - text.get_width() // 2, 240))

        
            elif self.tabvalue == 1:
                
                screen.fill((10, 10, 30))
        
                upgrades_text = font.render("Upgrades", True, (255, 255, 255))
                screen.blit(upgrades_text, (600 - upgrades_text.get_width() // 2, 100))
        
                for rect, up in zip(self.cards, self.upgrades):
                    cost = upgrade_cost(up)
                    draw_card(screen, rect, up["name"], up["level"], cost,
                    self.curency >= cost, self.card_font)
        
            elif self.tabvalue == 2:
                    
                screen.fill((10, 10, 30))
        
                # Draw the settings text
                achievements_text = font.render("Achievments/Milestones", True, (255, 255, 255))
                screen.blit(achievements_text, (400 - achievements_text.get_width() // 2, 100))

                for i, rect in enumerate(self.milestone_cells):
                    up = self.upgrades[i // 2]      # row number picks the upgrade
                    m = MILESTONES[i % 2]           # column picks the milestone
                    unlocked = up["level"] >= m["level"]
                    colour = (60, 70, 160) if unlocked else (30, 35, 80)
                    pygame.draw.rect(screen, colour, rect)
                    text_colour = (255, 255, 255) if unlocked else (150, 158, 180)
                    text = self.card_font.render(f"{up['name']}  Lv {m['level']}  x{m['reward']}", True, text_colour)
                    screen.blit(text, (rect.x + 15, rect.centery - text.get_height() // 2))
        
            elif self.tabvalue == 3:
        
                screen.fill((10, 10, 30))
        
                # Draw the settings text
                account_text = font.render("Account", True, (255, 255, 255))
                screen.blit(account_text, (400 - account_text.get_width() // 2, 100))
                    
            elif self.tabvalue == 4:
        
                screen.fill((10, 10, 30))
        
                    # Draw the settings text
                setting_text = font.render("Settings", True, (255, 255, 255))
                screen.blit(setting_text, (400 - setting_text.get_width() // 2, 100))           
        
            elif self.tabvalue == 5:
        
                screen.fill((10, 10, 30))
        
                # Draw the settings text
                Statiscs_text = font.render("Statistics", True, (255, 255, 255))
                screen.blit(Statiscs_text, (400 - Statiscs_text.get_width() // 2, 100))  

        
            pygame.draw.rect(screen, (0, 0, 139), sidebar)
            pygame.draw.rect(screen, (0, 0, 139), bottom_bar)

             # drawing, after you draw the bottom bar rect
            rate = self.bar_font.render(f"Per second: {self.idle_rate:.1f}", True, (255, 255, 255))
            screen.blit(rate, rate.get_rect(midleft=(bottom_bar.x + 40, bottom_bar.centery)))   

            #Draw the tabs
            pygame.draw.rect(screen, (70, 70, 200), tab1_rect)
            tab1_text = font.render("Player", True, (255, 255, 255))
            screen.blit(tab1_text, (tab1_rect.x + 10, tab1_rect.y + 10))

            pygame.draw.rect(screen, (70, 70, 200), tab2_rect)
            tab2_text = font.render("Shop", True, (255, 255, 255))
            screen.blit(tab2_text, (tab2_rect.x + 10, tab2_rect.y + 10))

            pygame.draw.rect(screen, (70, 70, 200), tab3_rect)
            tab3_text = font.render("Achievements", True, (255, 255, 255))
            screen.blit(tab3_text, (tab3_rect.x + 10, tab3_rect.y + 10))

            pygame.draw.rect(screen, (70, 70, 200), tab4_rect)
            tab1_text = font.render("Account", True, (255, 255, 255))
            screen.blit(tab1_text, (tab4_rect.x + 10, tab4_rect.y + 10))

            pygame.draw.rect(screen, (70, 70, 200), tab5_rect)
            tab2_text = font.render("Setting", True, (255, 255, 255))
            screen.blit(tab2_text, (tab5_rect.x + 10, tab5_rect.y + 10))

            pygame.draw.rect(screen, (70, 70, 200), tab6_rect)
            tab3_text = font.render("Statistics", True, (255, 255, 255))
            screen.blit(tab3_text, (tab6_rect.x + 10, tab6_rect.y + 10))


            dt = clock.tick(60) / 1000
            self.idle_rate = total_production(self.upgrades)
            self.curency += self.idle_rate * dt


             # Update the display and tick the clock
            clock.tick(60)
            pygame.display.flip()

# Set up the main game loop

SpaceIdleGame = Space_Idle("spaceIdle")
SpaceIdleGame.Run(True)


pygame.quit()