import pygame
pygame.init()

screen_width = 1100
screen_height = 900

screen = pygame.display.set_mode(size=(screen_width,screen_height))
bird = pygame.image.load("flappy_bird.png").convert_alpha()
print(bird.get_alpha())
bird_rect = bird.get_rect()
bird_rect.center =  (screen_width//2,screen_height//2)
run = True
while run:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    screen.fill((255, 255, 255)) 
    screen.blit(bird,bird_rect)
    pygame.display.update()
pygame.quit()