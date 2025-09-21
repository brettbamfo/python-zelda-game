import pygame
from math import sin

class Entity(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.frame_index = 0
        self.animation_speed = 0.15
        self.direction = pygame.math.Vector2()
    
    def move(self, speed):# shared with enemies
        if self.direction.magnitude() != 0: # vector has any kind of length 
            self.direction = self.direction.normalize() # we set the leght equal to 1
        
        self.hitbox.x += self.direction.x * speed
        self.collision('horizontal')
        self.hitbox.y += self.direction.y * speed
        self.collision('vertical')
        self.rect.center = self.hitbox.center
        
    def collision(self, direction): # shared with enemies
        if direction == 'horizontal':
            for sprite in self.obstacle_sprites:
                if sprite.hitbox.colliderect(self.hitbox): # we had rect before because we were moving the rect around the image/player, but now we want to move the hitbox in order to check for colisions and for overlaping
                    if self.direction.x > 0: #moving right collision
                        self.hitbox.right = sprite.hitbox.left
                    if self.direction.x < 0: #moving left collision
                        self.hitbox.left = sprite.hitbox.right
                        
        if direction == 'vertical':
            for sprite in self.obstacle_sprites:
                if sprite.hitbox.colliderect(self.hitbox):
                    if self.direction.y > 0: #moving down collision, go down -> hit obj -> obj pushes you up
                        self.hitbox.bottom = sprite.hitbox.top
                    if self.direction.y < 0: #moving up collision
                        self.hitbox.top = sprite.hitbox.bottom
        
    def wave_value(self):
        value = sin(pygame.time.get_ticks())
        if value >= 0:
            return 255
        else:
            return 0
        