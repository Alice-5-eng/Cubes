import pygame

class CW:
	def __init__(self, x,y, sizex, sizey, color):
		self.rect = pygame.Rect(x,y, sizex, sizey)
		self.color = color
		self.broken = False
		
	def draw(self, screen):
		pygame.draw.rect(screen, self.color, self.rect)
		pygame.draw.rect(screen, (0,0,0), self.rect, 5)
	
	def crush(self, cube):
		if not self.broken and self.rect.colliderect(cube.rect):
			if cube.color == self.color:
				self.broken = True