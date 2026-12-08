
import math
import pygame

from auth import run_login, load_progress

from pages.statistics import statistics_Page
from pages.player import Player_Page
from pages.shop import Shop_Page
from pages.setting import Setting_Page
from pages.fun import Facts_Page
from pages.account import Account_Page
from pages.milestone import Milestone_Page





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

WIDTH, HEIGHT = 1600, 1000
SIDEBAR_W, BOTTOM_H = 430, 170

sidebar = pygame.Rect(WIDTH - SIDEBAR_W, 0, SIDEBAR_W, HEIGHT)
bottom_bar = pygame.Rect(0, HEIGHT - BOTTOM_H, sidebar.x, BOTTOM_H)

# Used to create the buttons for updates and tabs
upgrade_rect = pygame.Rect(50, 450, 200, 60)
upgrade_idle_rect = pygame.Rect(50, 600, 200, 60)

tab1_rect = pygame.Rect(1210, 100, 330, 60)
tab2_rect = pygame.Rect(1210, 200, 330, 60)
tab3_rect = pygame.Rect(1210, 300, 330, 60)

tab4_rect = pygame.Rect(1210, 400, 330, 60)
tab5_rect = pygame.Rect(1210, 500, 330, 60)
tab6_rect = pygame.Rect(1210, 600, 330, 60)
tab7_rect = pygame.Rect(1210, 700, 330, 60)

MILESTONES =  [
    {"level": 10, "reward": 1.5},    # placeholders, confirm with the team
    {"level": 25, "reward": 1.25},
        ]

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
        self.upgrade_function = upgrade_cost
        self.upgrade_idle_cost = 10

        self.total_clicks = 0
        self.total_earned = 0
        self.upgrades_bought = 0
        self.time_played = 0

        self.idle_rate = 0

        self.cards = []
        self.card_font = pygame.font.SysFont(None, 36)

        self.notice = ""
        self.notice_timer = 0

        self.milestones = MILESTONES

        self.stat_font = pygame.font.SysFont(None, 64)
        self.small_font = pygame.font.SysFont(None, 32)

        self.Player_Page = Player_Page()
        self.stats_page = statistics_Page()
        self.milestone_page = Milestone_Page()
        self.Setting_Page = Setting_Page()
        self.account_page = Account_Page()
        self.shop_page = Shop_Page()
        self.fun_page = Facts_Page()

        bg = pygame.image.load("assets/background.jpg").convert()
        self.bg = pygame.transform.smoothscale(bg, (WIDTH, HEIGHT))

        self.upgrades = [
    {"name": "Coal Mining",   "base_cost": 10,  "production": 1,  "level": 0},
    {"name": "Copper Mining", "base_cost": 50,  "production": 3,  "level": 0},
    {"name": "Silver Mining", "base_cost": 150, "production": 8,  "level": 0},
    {"name": "Gold Mining",   "base_cost": 500, "production": 20, "level": 0},
    {"name": "Factory Production", "base_cost": 1500,  "production": 50,  "level": 0},  
    {"name": "Equipment Factory",  "base_cost": 5000,  "production": 150, "level": 0},   
    {"name": "Testing Factory",    "base_cost": 15000, "production": 400, "level": 0},  

]

        self.planets = [
    {"name": "Earth",      "unlocked": True,  "need": ""},
    {"name": "Mars",       "unlocked": False, "need": "Placeholder: reach Gold Mining Lv 10"},
    {"name": "Europa",     "unlocked": False, "need": "Placeholder: unlock Mars first"},
    {"name": "Nova Prime", "unlocked": False, "need": "Placeholder: unlock Europa first"},
                ]    

        self.planet_rects = [
            pygame.Rect(320 + i * 145, bottom_bar.y + 35, 130, 100) for i in range(4)
            ]
        
        self.planet_msg = ""
        self.planet_msg_timer = 0

    def try_buy(self, index):
        up = self.upgrades[index]
        cost = upgrade_cost(up)
        if self.curency >= cost:
            self.curency -= cost
            up["level"] += 1
            self.upgrades_bought += 1
            for m in MILESTONES:
                if up["level"] == m["level"]:
                    self.notice = f"{up['name']}: x{m['reward']} milestone!"
                    self.notice_timer = 3

    def reset_progress(self):
        self.curency = 0
        for up in self.upgrades:
            up["level"] = 0
            self.total_clicks = 0
            self.total_earned = 0
            self.upgrades_bought = 0
            self.time_played = 0
            self.notice_timer = 0

    def Run(self, IsGameRunning):
        self.isGameOn = IsGameRunning

        while self.isGameOn:

            screen.blit(self.bg, (0, 0))

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.isGameOn = False

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        
                        if tab1_rect.collidepoint(event.pos):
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

                        elif tab7_rect.collidepoint(event.pos):
                            self.tabvalue = 6

                        elif any(r.collidepoint(event.pos) for r in self.planet_rects):
                            for p, r in zip(self.planets, self.planet_rects):
                                if r.collidepoint(event.pos) and not p["unlocked"]:
                                    self.planet_msg = p["need"]
                                    self.planet_msg_timer = 3

                        if self.tabvalue == 0:
                        
                            self.Player_Page.handle_click(event.pos, self)

                        elif self.tabvalue == 1:

                            self.shop_page.handle_click(event.pos, self)
                            
                        elif self.tabvalue == 4:

                            self.Setting_Page.handle_click(event.pos, self)

                        elif self.tabvalue == 3:
                            self.account_page.handle_click(event.pos, self)

                        elif self.tabvalue == 6:
                            self.fun_page.handle_click(event.pos, self)
                            
                    # Update the game state based on the current tab

            if self.tabvalue == 0:
                    
                self.Player_Page.draw_page(screen, self)

            elif self.tabvalue == 1:
                
                self.shop_page.draw_page(screen, self)
        
            elif self.tabvalue == 2:
                    
              self.milestone_page.draw_page(screen, self)
        
            elif self.tabvalue == 3:

                self.account_page.draw_page(screen, self)
        
            elif self.tabvalue == 4:
        
                self.Setting_Page.draw_page(screen, self)
        
            elif self.tabvalue == 5:
        
                self.stats_page.draw_page(screen, self)

            elif self.tabvalue == 6:

                self.fun_page.draw_page(screen, self)

            self.account_page.update(clock.get_time() / 1000, self)

            pygame.draw.rect(screen, (12, 16, 38), sidebar)
            pygame.draw.rect(screen, (12, 16, 38), bottom_bar)
        
            for p, r in zip(self.planets, self.planet_rects):
                fill = (60, 70, 160) if p["unlocked"] else (20, 22, 60)
                pygame.draw.rect(screen, fill, r, border_radius=10)
                pygame.draw.rect(screen, (90, 100, 200), r, width=2, border_radius=10)
                colour = (255, 255, 255) if p["unlocked"] else (150, 158, 180)
                label = self.small_font.render(p["name"], True, colour)
                screen.blit(label, label.get_rect(center=r.center))

            if self.planet_msg_timer > 0:
                msg = self.small_font.render(self.planet_msg, True, (230, 180, 60))
                screen.blit(msg, msg.get_rect(midbottom=(sidebar.x // 2, bottom_bar.y - 10)))

           
            
            #Draw the tabs
            pygame.draw.rect(screen, (30, 40, 90), tab1_rect)
            tab1_text = font.render("Player", True, (235, 240, 255))
            screen.blit(tab1_text, (tab1_rect.x + 10, tab1_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), tab2_rect)
            tab2_text = font.render("Shop", True, (235, 240, 255))
            screen.blit(tab2_text, (tab2_rect.x + 10, tab2_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), tab3_rect)
            tab3_text = font.render("Milestones", True, (235, 240, 255))
            screen.blit(tab3_text, (tab3_rect.x + 10, tab3_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), tab4_rect)
            tab1_text = font.render("Account", True, (235, 240, 255))
            screen.blit(tab1_text, (tab4_rect.x + 10, tab4_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), tab5_rect)
            tab2_text = font.render("Setting", True, (235, 240, 255))
            screen.blit(tab2_text, (tab5_rect.x + 10, tab5_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), tab6_rect)
            tab3_text = font.render("Statistics", True, (235, 240, 255))
            screen.blit(tab3_text, (tab6_rect.x + 10, tab6_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), tab7_rect)
            tab3_text = font.render("Fun Facts!", True, (235, 240, 255))
            screen.blit(tab3_text, (tab7_rect.x + 10, tab7_rect.y + 10))

            if self.planet_msg_timer > 0:
                self.planet_msg_timer -= dt

            dt = clock.tick(60) / 1000
            self.idle_rate = total_production(self.upgrades)
            self.curency += self.idle_rate * dt

            self.total_earned += self.idle_rate * dt
            self.time_played += dt
            
             # Update the display and tick the clock
            clock.tick(60)
            pygame.display.flip()

# Set up the main game loop

SpaceIdleGame = Space_Idle("spaceIdle")
SpaceIdleGame.Run(True)


pygame.quit()