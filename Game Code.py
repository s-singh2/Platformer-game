import os
import random
import math
import pygame
import pickle
from pygame import mixer

pygame.init()
pygame.display.set_caption("GTA LUDHIANA")

block = pygame.image.load("content/block.png")
block2 = pygame.image.load('content/block2.png')
enemySprite = pygame.image.load('content/enemy.png')
restartImage = pygame.image.load('content/restart.png')
startImage = pygame.image.load('content/play.png')
quitImage = pygame.image.load('content/quit.png')
backgroundImage = pygame.image.load('backgrounds/bg1.png')
backgroundImage2 = pygame.image.load('backgrounds/bg2.png')
backgroundImage3 = pygame.image.load('backgrounds/bg3.png')

pygame.mixer.pre_init(44099, -16, 2, 512)
mixer.init()

soundCollect = pygame.mixer.Sound('content/coinCollect.wav')
soundCollect.set_volume(0.4)
soundJump = pygame.mixer.Sound('content/jump.wav')
soundJump.set_volume(0.25)
soundLose = pygame.mixer.Sound('content/lose.wav')
soundLose.set_volume(0.7)
soundWin = pygame.mixer.Sound('content/win.wav')
soundWin.set_volume(0.7)

width = 800
height = 800
fps = 60
velocity = 4
dead = 0
menu = True
levelCount = 1
points = 0

writingFont = pygame.font.SysFont('Arial', 40)
pointsText = pygame.font.SysFont('Arial', 25)
pointsColour = (255, 255, 100)

enemyGroup = pygame.sprite.Group()
spikeGroup = pygame.sprite.Group()
coinGroup = pygame.sprite.Group()
doorGroup = pygame.sprite.Group()
movingGroup = pygame.sprite.Group()

window = pygame.display.set_mode((width, height))

tileSize = 50

def newLevel(levelCount):
    enemyGroup.empty()
    spikeGroup.empty()
    doorGroup.empty()
    coinGroup.empty()
    movingGroup.empty()
    loadLevel = open(f'levels/Level{levelCount}_data', 'rb')
    objects = pickle.load(loadLevel)
    level = levelMap(objects)
    return level

def text(text, font, textCol, x, y):
    img = font.render(text, True, textCol)
    window.blit(img, (x, y))

class Button():
    def __init__(self, x, y, image, width, height):
        self.buttonImage = image
        self.buttonImage = pygame.transform.scale(self.buttonImage, (width, height))
        self.rect = self.buttonImage.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.clicked = False
        
    def design(self):
        reset = False
        position = pygame.mouse.get_pos()
        if self.rect.collidepoint(position):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                reset = True
                self.clicked = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
                
        window.blit(self.buttonImage, self.rect)
        return reset
        


class levelMap():
    def __init__(self, data):
        self.tileList = []
        rowCount = 0
        for row in data:
            colCount = 0
            for tile in row:
                if tile == 1:
                    item = pygame.transform.scale(block, (tileSize, tileSize))
                    itemRect = item.get_rect()
                    itemRect.x = colCount * tileSize
                    itemRect.y = rowCount * tileSize
                    tile = (item, itemRect)
                    self.tileList.append(tile)           
                if tile == 2:
                    item = pygame.transform.scale(block2, (tileSize, tileSize))
                    itemRect = item.get_rect()
                    itemRect.x = colCount * tileSize
                    itemRect.y = rowCount * tileSize
                    tile = (item, itemRect)
                    self.tileList.append(tile)            
                if tile == 3:
                    enemy = Enemy(colCount * tileSize, rowCount * tileSize-15)
                    enemyGroup.add(enemy)
                if tile == 4:
                    spike = Spikes(colCount * tileSize, rowCount * tileSize)
                    spikeGroup.add(spike)
                if tile == 5:
                    door = Door(colCount * tileSize, rowCount * tileSize)
                    doorGroup.add(door)
                if tile == 6:
                    coin = Coin(((colCount * tileSize) + 25), ((rowCount * tileSize) + 25))
                    coinGroup.add(coin)
                if tile == 7:
                    moving = MovingBlock(colCount * tileSize, rowCount * tileSize, 1, 0)
                    movingGroup.add(moving)
                if tile == 8:
                    moving = MovingBlock(colCount * tileSize, rowCount * tileSize, 0, 1)
                    movingGroup.add(moving)
                colCount = colCount + 1
            rowCount = rowCount + 1



            
    def design(self):
        for tile in self.tileList:
            window.blit(tile[0], tile[1])
                

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('content/enemy.png')
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.moveDirection = 1
        self.moveCounter = 0
    def update(self):
        self.rect.x = self.rect.x + self.moveDirection
        self.moveCounter = self.moveCounter + 1
        if self.moveCounter > 130:
            self.moveDirection = self.moveDirection * -1
            self.moveCounter = self.moveCounter * -1
            if self.moveCounter < -51:
                self.moveCounter = -51

class Spikes(pygame.sprite.Sprite):
	def __init__(self, x, y):
		pygame.sprite.Sprite.__init__(self)
		img = pygame.image.load('content/spike.png')
		self.image = pygame.transform.scale(img, (50, 50))
		self.rect = self.image.get_rect()
		self.rect.x = x
		self.rect.y = y

class Coin(pygame.sprite.Sprite):
	def __init__(self, x, y):
		pygame.sprite.Sprite.__init__(self)
		img = pygame.image.load('content/coinImage.png')
		self.image = pygame.transform.scale(img, (25, 25))
		self.rect = self.image.get_rect()
		self.rect.center = (x,y)
		
class Door(pygame.sprite.Sprite):
	def __init__(self, x, y):
		pygame.sprite.Sprite.__init__(self)
		img = pygame.image.load('content/door.png')
		self.image = pygame.transform.scale(img, (60, 60))
		self.rect = self.image.get_rect()
		self.rect.x = x
		self.rect.y = y
class MovingBlock(pygame.sprite.Sprite):
    def __init__(self, x, y, moveX, moveY):
        pygame.sprite.Sprite.__init__(self)
        img = pygame.image.load('content/block3.png')
        self.image = pygame.transform.scale(img, (50, 25))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.moveCounter = 0
        self.moveDirection = 1
        self.moveX = moveX
        self.moveY = moveY
        
    def update(self):
        self.rect.x = self.rect.x + self.moveDirection * self.moveX
        self.rect.y = self.rect.y + self.moveDirection * self.moveY
        self.moveCounter = self.moveCounter + 1
        if abs(self.moveCounter) > 130:
            self.moveDirection = self.moveDirection * -1
            self.moveCounter = self.moveCounter * -1


loadLevel = open(f'levels/Level{levelCount}_data', 'rb')
objects = pickle.load(loadLevel)
level = levelMap(objects)




class Character(pygame.sprite.Sprite):
    
    gravity = 1
    
    def __init__(self, x, y,):
        self.reset(x, y)

    def update(self, window, dead):
        if dead == 0:

            iterations = 4

            dx = 0
            dy = 0

            tresholdColumn = 20           

            keys = pygame.key.get_pressed()
            if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.jump == 0:
                soundJump.play()
                self.velY = -16
                self.jump = 1
            if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) == False and (self.air == False):
                self.jump = 0
            
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = dx - velocity
                self.count = self.count + 1
                self.flip = True

                
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = dx + velocity
                self.count = self.count + 1
                self.flip = False

                
            if (keys[pygame.K_LEFT] or keys[pygame.K_a]) == False and (keys[pygame.K_RIGHT] or keys[pygame.K_d]) == False:
                self.position = 0
                self.count = 0
                if self.flip == False:
                    self.player = self.rightSprites[self.position]
                else:
                    self.player = self.leftSprites[self.position]
                

            if self.count > iterations:
                self.count = 0
                self.position = self.position + 1
                if self.position >= 8:
                    self.position = 0
                if self.flip == False:
                    self.player = self.rightSprites[self.position]
                else:
                    self.player = self.leftSprites[self.position]
            

            self.velY = self.velY + self.gravity
            if self.velY >10:
                self.velY = 10
            dy = dy + self.velY
            self.air = True
            for tile in level.tileList:

                if tile[1].colliderect(self.rect.x + dx, self.rect.y, 40, 80):
                    dx = 0
                
                if tile[1].colliderect(self.rect.x, self.rect.y + dy, 40, 80):
                    if self.velY < 0:
                        dy = tile[1].bottom - self.rect.top
                        self.velY = 0
                    elif self.velY >= 0:
                        dy = tile[1].top - self.rect.bottom
                        self.velY = 0
                        self.air = False


            if pygame.sprite.spritecollide(self, spikeGroup, False):
                dead = 1
                soundLose.play()
            if pygame.sprite.spritecollide(self, enemyGroup, False):
                dead = 1
                soundLose.play()
            if pygame.sprite.spritecollide(self, doorGroup, False):
                dead = 2

            for block in movingGroup:
                if block.rect.colliderect(self.rect.x + dx, self.rect.y, 40, 80) == True:
                    dx = 0
                if block.rect.colliderect(self.rect.x, self.rect.y + dy, 40, 80) == True:
                    if abs((self.rect.top + dy) - block.rect.bottom)<tresholdColumn:
                        self.velY = 0
                        dy = block.rect.bottom - self.rect.top
                    if abs((self.rect.bottom + dy) - block.rect.top)<tresholdColumn:
                        self.rect.bottom = block.rect.top - 1
                        self.air = False                        
                        dy = 0
                    if block.moveX != 0:
                        self.rect.x = self.rect.x + block.moveDirection
                    
            self.rect.x = self.rect.x + dx
            self.rect.y = self.rect.y + dy



        elif dead == 1:
            self.player = self.deadPlayer
            text('You died!', writingFont, pointsColour, 440, 300)
            self.rect.y = self.rect.y - 5

        window.blit(self.player, self.rect)
        return dead
    def reset(self, x, y):
        self.leftSprites = []
        self.rightSprites = []
        self.position = 0
        self.count = 0
        self.n = 1
        while self.n != 9:
            rightSprite = pygame.image.load(f'content/sprite{self.n}.png')
            rightSprite = pygame.transform.scale(rightSprite, (40, 80))
            leftSprite = pygame.transform.flip(rightSprite, True, False)
            self.n = self.n + 1
            self.rightSprites.append(rightSprite)
            self.leftSprites.append(leftSprite)
            
        self.deadPlayer = pygame.image.load('content/dead.png')
        self.deadPlayer = pygame.transform.scale(self.deadPlayer, (80, 80))
        self.player = self.rightSprites[self.position]
        self.player = pygame.transform.scale(self.player, (40, 80))
        self.rect = self.player.get_rect()
        self.jump = 0
        self.rect.x = x
        self.rect.y = y
        self.velX = 0
        self.velY = 0
        self.air = True
        self.flip = False


startButton = Button(350, 400, startImage, 100, 100)
quitButton = Button(500, 400, quitImage, 200, 100)
      
def main(window):
    pygame.mixer.music.load('content/main.wav')
    pygame.mixer.music.play(-1, 0.0, 129)
    clock = pygame.time.Clock()
    
    global dead
    global levelCount
    global objects
    global level
    global points
    restartButton = Button(450, 400, restartImage, 100, 100)   
    character = Character(100, 870)
    pointsCoin = Coin(25, 25)

    run = True
    while run == True:
            
        clock.tick(fps)

        if levelCount == 1:    
            window.blit(backgroundImage, (0,0))
        elif levelCount == 2:
            window.blit(backgroundImage2, (0,0))
        elif levelCount == 3:
            window.blit(backgroundImage3, (0,0))
        level.design()
        dead = character.update(window, dead)
        if dead == 0:
            coinGroup.add(pointsCoin)
            enemyGroup.update()
            spikeGroup.update()
            doorGroup.update()
            movingGroup.update()
            if pygame.sprite.spritecollide(character, coinGroup, True):
                points = points + 1
                soundCollect.play()
            text('x ' + str(points), pointsText, pointsColour, 40, 10)
        if dead == 1:
            if restartButton.design() == True:
                objects = []
                level = newLevel(levelCount)
                character = Character(100, 870)
                dead = 0
                points = 0
        if dead == 2:
            levelCount = levelCount + 1
            if levelCount <=3:
                objects = []
                level = newLevel(levelCount)
                character = Character(100, 870)
                dead = 0
            else:
                text("You've won the game!", writingFont, pointsColour, 355, 500)
                soundWin.play()
                if restartButton.design() == True:
                    objects = []
                    levelCount = 1
                    level = newLevel(levelCount)
                    character = Character(100, 870)
                    dead = 0
                    points = 0
    
        enemyGroup.draw(window)
        spikeGroup.draw(window)
        coinGroup.draw(window)
        doorGroup.draw(window)
        movingGroup.draw(window)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                run = False
                break
        pygame.display.update()
    pygame.quit()

play = False
    
while menu == True:
    window.blit(backgroundImage, (0, 0))

    if menu == True:
        if quitButton.design() == True:
            menu = False
        if startButton.design() == True:
            play = True
            menu = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            menu = False

    pygame.display.update()

if play == True:
    main(window)
else:
    pygame.quit()
        



        



