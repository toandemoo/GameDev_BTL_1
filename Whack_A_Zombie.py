import pygame
import random
import sys


# Constants
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
FPS = 60

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Whack-A-Zombie")

# Replace UI cursor
pygame.mouse.set_visible(False)


# Fps
clock = pygame.time.Clock()


# Load assets
background = pygame.image.load('images/background_2.png')

hole = pygame.image.load('images/hole.png')
hole_scale = pygame.transform.scale(hole, (200, 100))

start_btn = pygame.image.load('images/start_btn.png')
start_btn_scale = pygame.transform.scale(start_btn, (200, 200))

restart_btn = pygame.image.load('images/restart_btn.png')
restart_btn_scale = pygame.transform.scale(restart_btn, (200, 200))

title_game = pygame.image.load('images/title_game.png')
title_game_scale = pygame.transform.scale(title_game, (400, 300))

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)  
YELLOW = (255, 255, 0)

# Tạo overlay màu đen mờ
overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
overlay.fill((0, 0, 0, 150)) # 150 = alpha, 0=trong suốt, 255=đen đặc


# Sounds
background_sound = pygame.mixer.music.load("sounds/background_sound.mp3")
pygame.mixer.music.play(-1)  # -1 = lặp vô hạn

hit_sound = pygame.mixer.Sound("sounds/hit_sound.mp3")
hit_sound.set_volume(0.2)

score_sound = pygame.mixer.Sound("sounds/score_sound.mp3")
score_sound.set_volume(0.2)



# Zombie life time
LifE_TIME = 800
spawn_time = 0
hide_time = 0
active = False
speed = 1
visible_time = 800


# Font
font = pygame.font.Font("fonts/lazy_dog.ttf", 36)
timer_title = font.render("Timer:", True, BLACK)
score_title = font.render("Score:", True, BLACK)
time_up = font.render("Time's Up!", True, YELLOW)


# position Hole
hole_pos = [(1,350), (150,400), (300,370), (150,300), (1,250), (300,250)]

# Zombie class
class Zombie(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.size_rect = (150, 200)
        self.images = []
        self.images_stun = []
        for i in range(0,5):
            img = pygame.image.load(f'images/zombie_{i}.png')
            img_scale = pygame.transform.scale(img, (150, 200))
            img_scale = img_scale.subsurface(pygame.Rect(0, 0, 150, 120))
            self.images.append(img_scale)
            
            img_stun = pygame.image.load(f'images/zombie_stun_{i}.png')
            img_stun_scale = pygame.transform.scale(img_stun, (150, 200))
            img_stun_scale = img_stun_scale.subsurface(pygame.Rect(0, 0, 150, 120))
            self.images_stun.append(img_stun_scale)
        
        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        
        self.life_time =  LifE_TIME
        self.spawn_time = 0
        self.state = "normal"
        
        
        
    def spawn(self):        
        # choose random position
        self.pos = random.choice(hole_pos)
        
        self.image = self.images[self.index]
        
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.pos[0] + 10, self.pos[1] - 65)        
        
        # set spawn time and active status
        self.spawn_time = pygame.time.get_ticks()

    def hit(self):
        if self.state == "normal":
            self.state = "hit"
            self.image = self.images_stun[self.index]
            self.timer = pygame.time.get_ticks()
    
    def update(self):
        now = pygame.time.get_ticks()
        # Handle zombie visibility
        if self.state == "normal" and now - self.spawn_time > self.life_time:
            self.spawn()
        elif self.state == "hit" and now - self.timer > 300:  # 0.3s hiệu ứng hit
            self.state = "normal"
            # # choose random image
            self.index = random.randint(0, 4)
            self.image = self.images[self.index]
               
# Malet class
class Malet(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.images = []
        for i in range(1, 3):
            img = pygame.image.load(f'images/malet_{i}.png')
            img_scale = pygame.transform.scale(img, (100, 100))
            self.images.append(img_scale)
            
        self.image = self.images[0]
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    def update(self):
        x, y = pygame.mouse.get_pos()
        self.rect.topleft = (x - 100 // 2, y - 100 // 2)
        
        if pygame.mouse.get_pressed()[0] == 1:
            hit_sound.play()
            self.image = self.images[1]
            
        if pygame.mouse.get_pressed()[0] == 0:
            self.image = self.images[0]

# Hole class    
class Hole(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))


# Create sprite groups - Zombie
zombie_group = pygame.sprite.Group()
zombie = Zombie()
zombie_group.add(zombie)

# Create sprite groups - Holes
Hole_group = pygame.sprite.Group()
for pos in hole_pos:
    hole = Hole(hole_scale, pos[0], pos[1])
    Hole_group.add(hole)

# Create sprite groups - Malet
Malet_group = pygame.sprite.Group()
malet = Malet()
Malet_group.add(malet)


# Game score
game_start = False
active = False
score = 0
miss = 0

# Timer
start_ticks = 0
TOTAL_TIME = 10 * 1000  # 10 giây (ms)


#Main game loop
run = True
i = 0
while run:
    clock.tick(FPS)
    
    # Draw background
    screen.blit(background, (0, 0))
    
    # Draw Tilte 
    screen.blit(timer_title, (20, 10))
    screen.blit(score_title, (400, 10))
    
    # Draw Score hit 
    score_hit = font.render(str(score), True, BLACK)
    screen.blit(score_hit, (430, 40))

    # Draw holes
    Hole_group.draw(screen)
    
    # Draw zombie
    zombie_group.draw(screen)
    zombie_group.update()
    
    
    if not game_start and active == False:
        time_start = font.render(str(10), True, BLACK)
        screen.blit(time_start, (40, 40))
    
        screen.blit(overlay, (0, 0))
        screen.blit(start_btn_scale, (150, 200))
        
        screen.blit(title_game_scale, (50, 50))
        
    if game_start == False and active == True:
        screen.blit(title_game_scale, (50, 0))
        
        time_start = font.render(str(0), True, BLACK)
        screen.blit(time_start, (40, 40))
        
        screen.blit(overlay, (0, 0))
        screen.blit(time_up, (180, 200))
        final_score = font.render(f"Hit: {score}", True, YELLOW)
        screen.blit(final_score, (200, 250))
        final_score = font.render(f"Miss: {miss}", True, YELLOW)
        screen.blit(final_score, (190, 300))
        screen.blit(restart_btn_scale, (150, 300))  
        
    if game_start: 
        screen.blit(title_game_scale, (50, 0))
        
        # Draw Timer
        now = pygame.time.get_ticks()
        elapsed = now - start_ticks
        remaining_ms = max(TOTAL_TIME - elapsed, 0)
        remaining_sec = remaining_ms // 1000  # chuyển sang giây
        timer_count = font.render(str(remaining_sec), True, BLACK)
        screen.blit(timer_count, (45, 40))
        
        if remaining_sec <= 0:
            game_start = False  
    
    # Draw malet
    Malet_group.draw(screen)
    Malet_group.update() 
            
    
    # Handle zombie visibility
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not game_start and not active:
                if start_btn_scale.get_rect(topleft=(150, 200)).collidepoint(event.pos):
                    game_start = True
                    active = True
                    start_ticks = pygame.time.get_ticks()  # reset timer
                    print("Game Started!")
                    continue
                
            elif not game_start and active:
                if restart_btn_scale.get_rect(topleft=(150, 250)).collidepoint(event.pos):
                    game_start = True
                    active = True
                    score = 0
                    miss = 0
                    start_ticks = pygame.time.get_ticks()  # reset timer
                    print("Game Restarted!")
            
            elif game_start:
                if zombie.state == "normal" and zombie.rect.collidepoint(event.pos):
                    print("Hit!")
                    score += 1
                    score_sound.play()
                    zombie.active = False
                    zombie.hit()
                else:
                    miss += 1
                    print("Miss!")

    pygame.display.update()
    
pygame.quit()
sys.exit()

 