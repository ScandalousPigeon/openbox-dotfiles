import pygame
from constants import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        pygame.screen.fill((0, 0, 0))
        pygame.display.flip()

if __name__ == "__main__":
    main()