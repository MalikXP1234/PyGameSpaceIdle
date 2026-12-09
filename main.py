
import math
import pygame

from login_screen import run_login 
import login_screen

# Initialize Pygame and sets up basic windows
pygame.init()
screen = pygame.display.set_mode((1600, 1000))
pygame.display.set_caption("Clicker")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 64)

username = login_screen.run_login(screen, clock)
if username is None:     
    pygame.quit()
    raise SystemExit
pygame.display.set_caption(f"Space Idle - {username}")


# Initialize Each idle page 
from pages.statistics import statistics_Page
from pages.player import Player_Page
from pages.shop import Shop_Page
from pages.setting import Setting_Page
from pages.fun import Facts_Page
from pages.account import Account_Page
from pages.milestone import Milestone_Page


WIDTH, HEIGHT = 1600, 1000
SIDEBAR_W, BOTTOM_H = 430, 170

# These functions and list is outside the main class so that it can be used for other systems and not be duplicated within the class

MILESTONES =  [
    {"level": 10, "reward": 1.5},    
    {"level": 25, "reward": 1.25},
        ]

# this upgrades the cost and change the value based on our design team's Game design document
def upgrade_cost(upgrade):
    return math.ceil(upgrade["base_cost"] * 1.15 ** upgrade["level"])

# Adds the multipler when the player reaches the milestone
def upgrade_multiplier(upgrade):
    mult = 1
    for m in MILESTONES:
        if upgrade["level"] >= m["level"]:
            mult *= m["reward"]
    return mult

# Updaes the output based on the level's upgrades and its muiltiplyer
def upgrade_output(upgrade):
    return upgrade["level"] * upgrade["production"] * upgrade_multiplier(upgrade)

# returns the value of idle produce currency
def total_production(upgrades):
    return sum(upgrade_output(up) for up in upgrades)

class Space_Idle:
    def __init__(self, name):

         # Displays the background space image
        bg = pygame.image.load("assets/background.jpg").convert()
        self.bg = pygame.transform.smoothscale(bg, (1600, 1000))
        
        # Values needed for the game to function
        self.name = name;
        self.isGameOn = False
        self.tabvalue = 0
        self.curency = 0
        self.currency_per_click = 1
        self.upgrade_cost = 10
        self.upgrade_function = upgrade_cost
        self.upgrade_idle_cost = 10
        self.total_clicks = 0
        self.total_earned = 0
        self.upgrades_bought = 0
        self.time_played = 0
        self.idle_rate = 0
        self.milestones = MILESTONES
        self.planet_msg = ""
        self.planet_msg_timer = 0

        # Used to create card for the idle
        self.cards = []
        self.card_font = pygame.font.SysFont(None, 36)
        self.stat_font = pygame.font.SysFont(None, 64)
        self.small_font = pygame.font.SysFont(None, 32)

        # Put each page's Value in each variable for easy access
        self.Player_Page = Player_Page()
        self.stats_page = statistics_Page()
        self.milestone_page = Milestone_Page()
        self.Setting_Page = Setting_Page()
        self.account_page = Account_Page()
        self.shop_page = Shop_Page()
        self.fun_page = Facts_Page()

        # Creates the screen barrier for the navigation and screen
        self.sidebar = pygame.Rect(1600 - 430, 0, 430, 1000)
        self.bottom_bar = pygame.Rect(0, 1000 - 170, self.sidebar.x, 170)

        # Creates all rects for Tab navigation
        self.player_rect = pygame.Rect(1210, 100, 330, 60)
        self.shop_rect = pygame.Rect(1210, 200, 330, 60)
        self.milestone_rect = pygame.Rect(1210, 300, 330, 60)
        self.account_rect = pygame.Rect(1210, 400, 330, 60)
        self.setting_rect = pygame.Rect(1210, 500, 330, 60)
        self.Statistcs_rect = pygame.Rect(1210, 600, 330, 60)
        self.funfact_rect = pygame.Rect(1210, 700, 330, 60)

        # Creates the nessasry 4 rect to be displayed
        self.planet_rects = [
        pygame.Rect(320 + i * 145, self.bottom_bar.y + 35, 130, 100) for i in range(4)
            ]

        # Creates the list needed for the planet navigation
        self.planets = [
            {"name": "Earth",      "unlocked": True,  "need": "You have already unlocked base planet"},
            {"name": "Mars",       "unlocked": False, "need": "Mission 1: reach Gold Mining Lv 10"},
            {"name": "Europa",     "unlocked": False, "need": "Mission 2: unlock Mars first"},
            {"name": "Nova Prime", "unlocked": False, "need": "Mission 3: unlock Europa first"},
                ]    

        # Creates the list needed for the upgrade rect/loop 
        self.upgrades = [
            {"name": "Coal Mining",   "base_cost": 10,  "production": 1,  "level": 0},
            {"name": "Copper Mining", "base_cost": 50,  "production": 3,  "level": 0},
            {"name": "Silver Mining", "base_cost": 150, "production": 8,  "level": 0},
            {"name": "Gold Mining",   "base_cost": 500, "production": 20, "level": 0},
            {"name": "Factory Production", "base_cost": 1500,  "production": 50,  "level": 0},  
            {"name": "Equipment Factory",  "base_cost": 5000,  "production": 150, "level": 0},   
            {"name": "Testing Factory",    "base_cost": 15000, "production": 400, "level": 0},  
            ]   

    # Checks if the user has enough currency to buy the upgrade
    def try_buy(self, index):

        # gets the value index from the list that the player has pressed
        up = self.upgrades[index]

        # gets the cost's value of the item
        cost = upgrade_cost(up)

        # Calcuates the remvoing currency and adding +1 to the upgrade
        if self.curency >= cost:
            self.curency -= cost
            up["level"] += 1
            self.upgrades_bought += 1


    # Resets all values and progress for the player to restart the game
    def reset_progress(self):

        self.curency = 0

        # removes and changes all main game varaibles to 0
        for up in self.upgrades:
            up["level"] = 0
            self.total_clicks = 0
            self.total_earned = 0
            self.upgrades_bought = 0
            self.time_played = 0


    # Main Run function that sets all of the game's pages and click collision
    def Run(self, IsGameRunning):
        self.isGameOn = IsGameRunning

        # If the game boolean is true, the game will run
        while self.isGameOn:

            # Creates the Image Background adds it to the screen
            screen.blit(self.bg, (0, 0))

            # Handles all click collision and events
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.isGameOn = False

                # Checks the various click functions using a loop
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                        # This loop controls if the player clicks on the tab to switch pages on the home page
                        
                        if self.player_rect.collidepoint(event.pos):
                            self.tabvalue = 0
            
                        elif self.shop_rect.collidepoint(event.pos):
                            self.tabvalue = 1  
            
                        elif self.milestone_rect.collidepoint(event.pos):
                            self.tabvalue = 2    
            
                        elif self.account_rect.collidepoint(event.pos):
                            self.tabvalue = 3
            
                        elif self.setting_rect.collidepoint(event.pos):
                            self.tabvalue = 4
                            
                        elif self.Statistcs_rect.collidepoint(event.pos):
                            self.tabvalue = 5 

                        elif self.funfact_rect.collidepoint(event.pos):
                            self.tabvalue = 6

                        # this checks if any planet rects are being pressed and gives the correct output

                        elif any(r.collidepoint(event.pos) for r in self.planet_rects):
                            for p, r in zip(self.planets, self.planet_rects):
                                if r.collidepoint(event.pos) and not p["unlocked"]:
                                    self.planet_msg = p["need"]
                                    self.planet_msg_timer = 3

                        # This loop checks the ingame click collision based on certain pages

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
                            
            #Changes the page depending on the value of the tab. Each page gets drawn upon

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

            # Sidebar and bottom bar gets drawn first so the planets can appear above
            pygame.draw.rect(screen, (12, 16, 38), self.sidebar)
            pygame.draw.rect(screen, (12, 16, 38), self.bottom_bar)

            # Creates the 4 base planets 
            for planet, rect in zip(self.planets, self.planet_rects):
                fill = (60, 70, 160) if planet["unlocked"] else (20, 22, 60)
                pygame.draw.rect(screen, fill, rect, border_radius=10)
                pygame.draw.rect(screen, (90, 100, 200), rect, width=2, border_radius=10)
                colour = (255, 255, 255) if planet["unlocked"] else (150, 158, 180)
                label = self.small_font.render(planet["name"], True, colour)
                screen.blit(label, label.get_rect(center=rect.center))

            # Uses the planet's timer to display the message if the user clicks on the planet
            if self.planet_msg_timer > 0:
                msg = self.small_font.render(self.planet_msg, True, (230, 180, 60))
                screen.blit(msg, msg.get_rect(midbottom=(self.sidebar.x // 2, self.bottom_bar.y - 10)))

            # Decrement the timer
            if self.planet_msg_timer > 0:
                self.planet_msg_timer -= dt

            # Draw the tab rects here last so it above the sidebar
            pygame.draw.rect(screen, (30, 40, 90), self.player_rect)
            tab1_text = font.render("Player", True, (235, 240, 255))
            screen.blit(tab1_text, (self.player_rect.x + 10, self.player_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), self.shop_rect)
            tab2_text = font.render("Shop", True, (235, 240, 255))
            screen.blit(tab2_text, (self.shop_rect.x + 10, self.shop_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), self.milestone_rect)
            tab3_text = font.render("Milestones", True, (235, 240, 255))
            screen.blit(tab3_text, (self.milestone_rect.x + 10, self.milestone_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), self.account_rect)
            tab1_text = font.render("Account", True, (235, 240, 255))
            screen.blit(tab1_text, (self.account_rect.x + 10, self.account_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), self.setting_rect)
            tab2_text = font.render("Setting", True, (235, 240, 255))
            screen.blit(tab2_text, (self.setting_rect.x + 10, self.setting_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), self.Statistcs_rect)
            tab3_text = font.render("Statistics", True, (235, 240, 255))
            screen.blit(tab3_text, (self.Statistcs_rect.x + 10, self.Statistcs_rect.y + 10))

            pygame.draw.rect(screen, (30, 40, 90), self.funfact_rect)
            tab3_text = font.render("Fun Facts!", True, (235, 240, 255))
            screen.blit(tab3_text, (self.funfact_rect.x + 10, self.funfact_rect.y + 10))

            #calcuates all time related game variables that is needed from the clock timer
            dt = clock.tick(60) / 1000
            self.idle_rate = total_production(self.upgrades)
            self.curency += self.idle_rate * dt
            self.total_earned += self.idle_rate * dt
            self.time_played += dt
            
             # Update the display and tick the clock
            clock.tick(60)
            pygame.display.flip()


# Runs the game

SpaceIdleGame = Space_Idle("spaceIdle")
SpaceIdleGame.Run(True)


pygame.quit()