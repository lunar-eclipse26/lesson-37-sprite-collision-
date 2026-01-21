import pygame
import random
screen_width, screen_height = 500, 400
movement_speed = 5
font_size = 72
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("The contact of multiple sprites resulting in a collision")
background_image = pygame.transform.scale(
    pygame.image.load("jjk background.jpg"),
    (screen_width, screen_height)
)
font = pygame.font.SysFont("Comic Sans", font_size)
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(pygame.Color("dodgerblue"))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()
    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, screen_width - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, screen_height - self.rect.height), 0)
    def change_color(self):
        new_color = random.choice([
            pygame.Color("red"),
            pygame.Color("green"),
            pygame.Color("blue"),
            pygame.Color("yellow"),
            pygame.Color("purple"),
            pygame.Color("orange"),
            pygame.Color("white"),
            pygame.Color("black")
        ])
        self.image.fill(new_color)
    def random_position(self):
        self.rect.x = random.randint(0, screen_width - self.rect.width)
        self.rect.y = random.randint(0, screen_height - self.rect.height)
all_sprites = pygame.sprite.Group()
sprite1 = Sprite(pygame.Color("black"), 20, 30)
sprite1.random_position()
sprite2 = Sprite(pygame.Color("red"), 20, 30)
sprite2.random_position()
all_sprites.add(sprite1, sprite2)
clock = pygame.time.Clock()
running = True
colliding = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_x
        ):
            running = False
    keys = pygame.key.get_pressed()
    x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * movement_speed
    y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * movement_speed
    sprite1.move(x_change, y_change)
    if sprite1.rect.colliderect(sprite2.rect):
        if not colliding:
            sprite1.change_color()
            sprite2.change_color()
            sprite2.random_position()
            colliding = True
    else:
        colliding = False
    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(90)
pygame.quit()