from operator import truediv

import pygame
print('Setup Start')
pygame.init()
window = pygame.display.set_mode(size=(600, 480))
print('setup end')
print('loop Start')
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() # abrir
            quit() #fechar