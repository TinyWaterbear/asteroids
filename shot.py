import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
	def __init__(self, x, y, color="yellow", line_width=2):
		super().__init__(x, y, SHOT_RADIUS)
		self.color = color
		self.line_width = LINE_WIDTH

	def draw(self, screen):
		pygame.draw.circle(screen, self.color, self.position, self.radius, self.line_width)

	def update(self, dt):
		self.position += self.velocity * dt
