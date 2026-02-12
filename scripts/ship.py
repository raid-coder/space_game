class ship:
    def __init__(self, image, position, speed):
        self.image = image
        self.position = position # [x, y]
        self.speed = speed # [x, y]
        self.health = 10
        self.cooldown = 60

    def move(self):
        self.position[0] = self.position[0] + self.speed[0]
        self.position[1] = self.position[1] + self.speed[1]
        self.speed[0] *= 0.95
        self.speed[1] *= 0.95

    def render(self, screen):
        screen.blit(self.image, self.position)
