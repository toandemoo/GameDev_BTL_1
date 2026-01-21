import pygame, sys

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
FPS = 60

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# Load hố
hole_img = pygame.image.load("images/hole.png").convert_alpha()
hole_img = pygame.transform.scale(hole_img, (150, 200))


full_image = pygame.image.load("images/zombie_0.png").convert_alpha()
full_image = pygame.transform.scale(full_image, (150, 200))

print(hole_img.get_height())
print(full_image.get_height())



class Popup(pygame.sprite.Sprite):
    def __init__(self, hole_pos, speed=5, visible_time=1000):
        super().__init__()
        # 1 ảnh duy nhất
        self.full_image = pygame.image.load("images/zombie_0.png").convert_alpha()
        self.full_image = pygame.transform.scale(self.full_image, (150, 200))
        
        self.image = None
        self.sub_image = None
        self.rect = None
        
        # # Vị trí hố
        self.hole_pos = (100, 200)
        self.current_top = 0
        self.target_top = self.hole_pos[1] + self.full_image.get_height()//2 - 150  # vị trí nổi lên
        
        self.a = 0
        
        
        # # Trạng thái
        self.state = "hidden"  # hidden, popping, visible, retracting
        self.speed = speed
        self.visible_time = visible_time
        self.timer = 0

    def spawn(self):
        self.state = "popping"
        self.timer = pygame.time.get_ticks()
        
        self.current_top = self.hole_pos[1] + self.full_image.get_height()//2 - 30  # dưới hố
        
        self.image = self.full_image
        self.rect = self.image.get_rect()
        self.rect.left = self.hole_pos[0] - 5
        self.rect.top = self.current_top
        
        self.sub_image = self.image.subsurface((0, 40, self.full_image.get_width(), 0))


    def update(self):
        now = pygame.time.get_ticks()
        
        if self.state == "hidden":
            if now - self.timer > 2000:  # delay 1s trước khi pop
                self.spawn()

        elif self.state == "popping":
            self.current_top -= self.speed  # di chuyển lên
            
            if self.current_top <= self.target_top:
                self.current_top = self.target_top
                self.state = "visible"
                self.timer = now
                print("visible")
     
            if self.a < self.full_image.get_height():
                self.a += 6.5
            self.sub_image = self.image.subsurface((0, 0, self.full_image.get_width(), self.a))
            
            self.rect.top = self.current_top
            

        elif self.state == "visible":
            if now - self.timer >= self.visible_time:
                self.state = "retracting"
                
        elif self.state == "retracting":
            self.current_top += self.speed  # chui xuống
            if self.current_top >= self.hole_pos[1] + self.full_image.get_height():
                self.current_top = self.hole_pos[1] + self.full_image.get_height()
                self.state = "hidden"
                self.timer = now
            self.rect.top = self.current_top
            if self.a > 0:
                self.a -= 6.5
            self.sub_image = self.image.subsurface((0, 0, self.full_image.get_width(), self.a))

# # --- Main ---
popup_group = pygame.sprite.Group()
popup = Popup((100, 200))  # miệng hố
popup_group.add(popup)

running = True
now = 0 
while running:
    clock.tick(FPS)
    now = pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))
    delay = 1000
    
    screen.blit(hole_img, (100, 200))
    
    # Vẽ zombie trước
    for sprite in popup_group:
        if sprite.state != "hidden":
            screen.blit(sprite.sub_image, sprite.rect)

    popup_group.update()
    
    pygame.display.update()

pygame.quit()
sys.exit()
