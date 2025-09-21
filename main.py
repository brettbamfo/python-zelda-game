import pygame
import sys
from settings import *
from level import Level
from debug import debug
from player import *

# wsad is to move j if to use a weapon and q is to change weapon

class Game:
    def __init__(self):
        
        pygame.init() 
        self.screen = pygame.display.set_mode((WIDTH, HEIGTH))
        pygame.display.set_caption('babies vs grannies')
        self.clock = pygame.time.Clock()
        
        self.level = Level() # creating an instance of our level run
        
        # sound
        main_sound = pygame.mixer.Sound('../Final Project/audio/2 days into college- Aimee Carty.ogg')
        main_sound.play(loops = - 1)
    
    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
        
            self.screen.fill(WATER_COLOR)
            self.level.run() # running it inside the loop
            pygame.display.update() # Updating any changes to the screen b/c WIN int is being called to be filled
            self.clock.tick(FPS)

if __name__ == '__main__':
    game = Game()
    game.run()
    