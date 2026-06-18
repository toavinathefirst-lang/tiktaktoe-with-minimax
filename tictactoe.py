import sys
import random
import pygame

from constants import WIDTH, HEIGHT, BG_COLOR, LINE_COLOR, SQUARE_SIZE, LINE_WIDTH

#PYGAME
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
screen.fill(BG_COLOR)
pygame.display.set_caption("Tic Tac Toe AI")

class Game:
    def __init__(self):
        pass

    @staticmethod
    def show_lines():
        #vertical
        def draw_vertical_line():
            pygame.draw.line(screen,LINE_COLOR,
                             (SQUARE_SIZE,0),(SQUARE_SIZE,HEIGHT),
                             LINE_WIDTH)
            pygame.draw.line(screen, LINE_COLOR,
                             (WIDTH-SQUARE_SIZE, 0), (WIDTH-SQUARE_SIZE, HEIGHT),
                             LINE_WIDTH
                             )
        draw_vertical_line()
        #horizontal

        def draw_horizontal_line():
            pygame.draw.line(screen, LINE_COLOR,
                             ( 0,SQUARE_SIZE), (WIDTH, SQUARE_SIZE),
                             LINE_WIDTH)
            pygame.draw.line(screen, LINE_COLOR,
                             (0, HEIGHT-SQUARE_SIZE), (WIDTH, HEIGHT-SQUARE_SIZE),
                             LINE_WIDTH)
        draw_horizontal_line()

def main():

    game = Game()
    game.show_lines()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        pygame.display.update()
main()