import pygame
from classes.boards import Board
from constants import *

class Game:
    def __init__(self):
        self.board = Board()
        self.show_lines()

    @staticmethod
    def show_lines():
        # vertical
        def draw_vertical_line():
            pygame.draw.line(screen, LINE_COLOR,
                             (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT),
                             LINE_WIDTH)
            pygame.draw.line(screen, LINE_COLOR,
                             (WIDTH - SQUARE_SIZE, 0), (WIDTH - SQUARE_SIZE, HEIGHT),
                             LINE_WIDTH)
        draw_vertical_line()

        # horizontal
        def draw_horizontal_line():
            pygame.draw.line(screen, LINE_COLOR,
                             (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE),
                             LINE_WIDTH)
            pygame.draw.line(screen, LINE_COLOR,
                             (0, HEIGHT - SQUARE_SIZE), (WIDTH, HEIGHT - SQUARE_SIZE),
                             LINE_WIDTH)
        draw_horizontal_line()