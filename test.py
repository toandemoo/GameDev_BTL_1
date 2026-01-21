import pygame, sys

# --- CONFIG ---
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
FPS = 60

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# --- Load images ---
hole_img = pygame.image.load("images/hole.png").convert_alpha()
hole_img = pygame.transform.scale(hole_img, (150, 60))

full_image = pygame.image.load("images/zombie_0.png").convert_alpha()
full_image = pygame.transform.scale(full_image, (150, 200))

# --- Popup Class ---
class Popup(pygame.sprite.Sprite):
    def __init__(self, hole_pos, speed=2, visible_time=1000):
        super().__init__()
        self.full_image = full_image
        self.speed = speed
        self.visible_time = visible_time
        self.hole_pos = hole_pos  # (x, y) vị trí miệng hố

        self.a = 0  # chiều cao hiện ra
        self.state = "hidden"
        self.timer = pygame.time.get_ticks()

        # rect ban đầu
        self.rect = pygame.Rect(0, 0, full_image.get_width(), 0)
        self.rect.midbottom = (
            self.hole_pos[0] + hole_img.get_width() // 2,
            self.hole_pos[1] + hole_img.get_height() // 2
        )

    def spawn(self):
        self.state = "popping"
        self.timer = pygame.time.get_ticks()
        self.a = 0

    def update(self):
        now = pygame.time.get_ticks()

        if self.state == "hidden":
            if now - self.timer > 1000:  # delay 1s trước khi xuất hiện
                self.spawn()

        elif self.state == "popping":
            # tăng chiều cao và di chuyển lên
            self.a += self.speed
            self.rect.y -= self.speed
            if self.a >= self.full_image.get_height():
                self.a = self.full_image.get_height()
                self.state = "visible"
                self.timer = now

        elif self.state == "visible":
            if now - self.timer >= self.visible_time:
                self.state = "retracting"

        elif self.state == "retracting":
            # giảm chiều cao và di chuyển xuống
            self.a -= self.speed
            self.rect.y += self.speed
            if self.a <= 0:
                self.a = 0
                self.state = "hidden"
                self.timer = now

        # cắt bức ảnh theo chiều cao hiện tại
        if self.a > 0:
            self.image = self.full_image.subsurface(
                pygame.Rect(0, self.full_image.get_height() - self.a,
                            self.full_image.get_width(), self.a)
            )
            # cập nhật rect midbottom để bám hố
            self.rect = self.image.get_rect(midbottom=self.rect.midbottom)

# --- Main ---
popup = Popup((175, 300))
popup_group = pygame.sprite.Group(popup)

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    # Update
    popup_group.update()

    # Draw zombie trước
    if popup.a > 0:
        screen.blit(popup.image, popup.rect)

    # Draw hole (che zombie một phần)
    screen.blit(hole_img, popup.hole_pos)

    pygame.display.flip()

pygame.quit()
sys.exit()
