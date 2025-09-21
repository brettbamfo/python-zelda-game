import pygame
from settings import *

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, groups, sprite_type, surface = pygame.Surface((TILESIZE, TILESIZE))):
        super().__init__(groups)
        self.sprite_type = sprite_type # helps to help affect the objects like enemies around
        y_offset = HITBOX_OFFSET[sprite_type]
        self.image = surface  #need this).convert_alpha() # creating the rock spirte
        if sprite_type == 'object':
            # do an offset
            self.rect = self.image.get_rect(topleft = (pos[0], pos[1] - TILESIZE))
        else:
            self.rect = self.image.get_rect(topleft = pos) # full size of the image
        
        self.hitbox = self.rect.inflate(0, y_offset) #takes a rectangle and changes size, using 2 arguments, the arguments shrink the y rectangle by -5 on each side
        
        

    