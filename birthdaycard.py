import pygame
import time
pygame.init()
screen=pygame.display.set_mode((356,470))
pygame.display.set_caption("birthdaycard")
birthdaycard1=pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\birthdaycard.png")
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run = False
            pygame.quit() 
    screen.fill("blue") 
    screen.blit(birthdaycard1,(0,0))
    pygame.display.update() 
    time.sleep(2)
    font = pygame.font.SysFont("calibri",20)
    text= font.render("wish you a very happy birthday",True,"black")
    cake1=pygame.image.load("C:\\Users\\Hp\\Desktop\\Pro Game Development\\cake.png")
    cake1=pygame.transform.scale(cake1,(356,470))
    screen.fill("blue") 
    screen.blit(cake1,(0,0))
    screen.blit(text,(50,10))
    pygame.display.update() 
    time.sleep(2)
    