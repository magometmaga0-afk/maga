import pygame
pygame.init()
pygame.display.set_mode((600,800))
pygame.display.set_caption("игра ")

runing = True
while runing:
    for event in pygame.event.get():
        if event.type == pygame.Quit:
            runing = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    print("x")
                    runing = False
                    
pygame.quit()