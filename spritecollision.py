import pygame
import random

SCREEN_WIDTH, SCREEN_HEIGHT = 500,400
MOVEMENT_SPEED = 8
FONT_SIZE = 68

pygame.init()

background_image = pygame.display.transform(pygame.image.load('space_bg.jpg'))

font = pygame.font.SysFont("New York Times", FONT_SIZE)

class Sprite(pygame.sprite.Sprite):

    def __init__(self,color,width,height):
        super().__init__
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.color('RED'))
        pygame.draw.rect(self.image, color, pygame.Rect(0,0, width, height))
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        max(min(self.rect.x + SCREEN_WIDTH, x_change - self.rect.width))
        max(min(self.rect.y + SCREEN_HEIGHT, y_change - self.rect.height))

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision")
all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.color('black') ,20, 30)
sprite1.rect.x, sprite1.rect.y = random.randint(0, SCREEN_WIDTH - sprite1.rect.width, 0, SCREEN_HEIGHT - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.color('red') ,20, 30)
sprite2.rect.x, sprite2.rect.y = random.randint(0, SCREEN_WIDTH - sprite2.rect.width, 0, SCREEN_HEIGHT - sprite2.rect.height)
