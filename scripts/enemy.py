import pygame

class enemy:
    def __init__(self, position, speed):
        self.position = position
        self.speed = speed
    
    def move(self):
        self.position[0] = self.position[0] + self.speed[0]
        self.position[1] = self.position[1] + self.speed[1]

    def render(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), (self.position[0], self.position[1], 50, 50))