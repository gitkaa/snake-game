import pygame

from random import randint


class Food:
    def __init__(self, maxX, maxY, blockSize):
        self.maxX = maxX
        self.maxY = maxY
        self.blockSize = blockSize
        self.image = pygame.image.load("assets/food.png").convert_alpha()
        self.sfx = pygame.mixer.Sound('assets/sfx1.wav')
        self.reset()

    def draw(self, surface):
        surface.blit(self.image, (self.x * self.blockSize,
                                  self.y * self.blockSize))

    def sound(self):
        self.sfx.play()

    def reset(self):
        '''
        Reset the game
        '''
        print(f"resetting food: maxX={self.maxX}, maxY={self.maxY}")
        # self.player = Player(3, 3, self.blockSize, pygame.Color('red'))
        # self.food = Food(randint(0,self.maxX-1), randint(0,self.maxY-1), self.blockSize)
        self.x = randint(0, self.maxX - 1)
        self.y = randint(0, self.maxY - 1)