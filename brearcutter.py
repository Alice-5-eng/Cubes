#imports
import pygame
import random

#class knife
class Knife:
    def __init__(self, x: int, y: int):
        # knife photo png
        self.image = pygame.image.load("Knife.png").convert_alpha()
        # position
        self.rect = self.image.get_rect(topleft=(x, y))
        
        # flags
        self.picked_up = False   # have knife
        self.holder = None       # who is holder


	#update knife pos function
    def update_position(self):
        #if someone have knife update position like holder
        if self.picked_up and self.holder:
            #take center
            self.rect.center = self.holder.rect.center


	# has knife picked up
    def try_pick(self, cube):
        #if alive and knife is not holding pick it up
        if cube.alive and not self.picked_up:
            if cube.rect.colliderect(self.rect):
                self.picked_up = True
                self.holder = cube
                cube.has_knife = True


	# drop knife function
    def drop_away(self, source_cube, distance: int = 100):
        # no holder
        self.picked_up = False
        self.holder.has_knife = False
        self.holder = None

        # cords knife in holdet
        cx, cy = source_cube.rect.center
        # random drop way
        dx = random.choice([-1, 1])
        dy = random.choice([-1, 1])

        # knife new positio
        self.rect.centerx = cx + dx * distance
        self.rect.centery = cy + dy * distance


	#draw knife function
    def draw(self, surface):
        surface.blit(self.image, self.rect)