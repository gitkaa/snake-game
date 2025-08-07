import pygame
from pygame.locals import *

from Player import Player

from Food import Food

class Game:

    # from random import randint
    # from Food import Food
    def __init__(self):
        # initialize pygame
        pygame.init()
        pygame.display.set_caption('SNAKE GAME')

        # timing parameters
        self.clock = pygame.time.Clock()
        self.FPS = 60
        self.gameSpeed = 5# update player every 3 frames

        # graphics
        self.maxX = 20
        self.maxY = 20
        self.blockSize = 40
        self.windowWidth = self.maxX * self.blockSize
        self.windowHeight = self.maxY * self.blockSize
        self.screen = pygame.display.set_mode(
            (self.windowWidth, self.windowHeight),
            pygame.HWSURFACE)
        self.bgImage = pygame.image.load("assets/bg.jpg").convert()


        self.reset()

    def reset(self):
        '''
        Reset the game
        '''
        self.player = Player(3, 3, self.blockSize, pygame.Color('red'))
        self.food = Food(self.maxX, self.maxY, self.blockSize)
        pass
    def update(self): 
        '''
        Update vairous game objects
        '''
        self.player.update()

        # Get head position
        head_x, head_y = self.player.body[-1]

        # Check collision with walls
        if head_x < 0 or head_x >= self.maxX or head_y < 0 or head_y >= self.maxY:
            print("Snake died: out of bounds.")
            self.game_over()
            pygame.quit()
            exit()

        #eat food
        if self.player.body[0] == (self.food.x, self.food.y):
            self.food.sound()
            self.player.length += 1
            self.food.reset()

        #eat itself
        if self.player.body[-1] in self.player.body[:-1]:
            print("Snake died: collision with self.")
            self.game_over()
            pygame.quit()
            exit()  # or any way to stop the game

        # draw
        self.screen.blit(self.bgImage, (0, 0))
        self.player.draw(self.screen)
        self.food.draw(self.screen)
        pygame.display.flip()

        pass
    

    #Game over when eat itself 
    def game_over(self):
        font = pygame.font.SysFont("assets/Goldman-Bold.ttf", 49)
        text1 = font.render('Game Over!', True, pygame.Color('red'))
        text3 = font.render('R = Restart | Q = Quit', True, pygame.Color('red'))
        
        rect1 = text1.get_rect(center=(self.windowWidth // 2, self.windowHeight // 2 - 60))
        rect3 = text3.get_rect(center=(self.windowWidth // 2, self.windowHeight // 2 + 30))
        
        self.screen.blit(self.bgImage, (0, 0))
        self.screen.blit(text1, rect1)
        self.screen.blit(text3, rect3)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get(): #gets all the events (like key presses, window closing, etc.)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset()
                        self.run()
                        waiting = False
                    elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()
                
        pass 


    def run(self):
        '''
        Main game loop
        '''
        frame_count = 0
        # Loop forever
        while (True):
            pygame.event.pump()
            keys = pygame.key.get_pressed()

            if (keys[K_RIGHT]) or (keys[K_d]):
                self.player.moveRight()

            if (keys[K_LEFT]) or (keys[K_a]):
                self.player.moveLeft()


            if (keys[K_UP]) or (keys[K_w]):
                self.player.moveUp()


            if (keys[K_DOWN]) or (keys[K_s]):
                self.player.moveDown()


            # Exit the game
            if (keys[K_ESCAPE]):
                break

            # update the game
            if frame_count > self.gameSpeed:
                self.update()
                frame_count = 0

            frame_count += 1


            # limit game speed
            self.clock.tick(self.FPS)

        pygame.quit()