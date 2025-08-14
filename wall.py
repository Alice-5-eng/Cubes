
import pygame
#import


#wall class
class Wall:
    def __init__(self, x, y, size1, size2, color):
        #x,y - position 
        # size1 - x size
        #size2 - y size
        #color - color
        self.rect  = pygame.Rect(x, y, size1, size2)
        self.color = color
	
	
	#draw wall functuon
    def draw(self, screen, border_color):	
    	#wall
        pygame.draw.rect(screen, self.color, self.rect)
        #wall border
        pygame.draw.rect(screen, border_color, self.rect, 5)