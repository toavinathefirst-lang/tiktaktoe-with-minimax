import sys
import pygame
from classes.Game import Game

from constants import screen, BG_COLOR

screen.fill(BG_COLOR)
pygame.display.set_caption("Tic Tac Toe AI")


def main():
    game = Game()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        pygame.display.update()


main()