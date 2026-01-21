import pygame
import random

# --- Khởi tạo Pygame ---
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Whack-a-Zombie Example")
clock = pygame.time.Clock()

# --- Vị trí các lỗ ---
positions = [(50, 100), (150, 100), (250, 100),
             (350, 100), (100, 250), (250, 250)]

# --- Zombie Class ---
class Zombie(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect(topleft=pos)
        self.timer = 0  # thời gian zombie hiện
        self.active = True

    def update(self, dt):
        if self.active:
            self.timer += dt
            if self.timer > 2000:  # zombie biến mất sau 2 giây
                self.kill()  # remove khỏi group

# --- Sprite Group ---
zombie_group = pygame.sprite.Group()

# --- Spawn Timer ---
spawn_timer = 0
SPAWN_INTERVAL = 1500  # 1.5 giây

# --- Game Loop ---
running = True
while running:
    dt = clock.tick(60)  # mili giây mỗi frame
    
    # --- Xử lý sự kiện ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            for zombie in zombie_group:
                if zombie.rect.collidepoint(event.pos):
                    zombie.kill()  # đập zombie
                    print("Hit!")

    # --- Spawn zombie 2 vị trí ngẫu nhiên ---
    spawn_timer += dt
    if spawn_timer > SPAWN_INTERVAL:
        pos1, pos2 = random.sample(positions, 2)
        zombie_group.add(Zombie(pos1), Zombie(pos2))
        spawn_timer = 0

    # --- Update zombies ---
    zombie_group.update(dt)

    # --- Vẽ ---
    screen.fill((50, 50, 50))  # background màu xám
    zombie_group.draw(screen)
    pygame.display.flip()

pygame.quit()
