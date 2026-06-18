import sys
import random
import pygame

from constants import WIDTH, HEIGHT, BG_COLOR

#PYGAME
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill(BG_COLOR)
pygame.display.set_caption("Tic Tac Toe AI")

class Game:
    def __init__(self):
        pass

    def show_lines(self):
        pass
def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        pygame.display.update()
main()