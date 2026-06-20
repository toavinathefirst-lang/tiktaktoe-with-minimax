import pygame
import numpy as np
from constants import ROWS, COLS, CIRCLE_COLOR, screen, LINE_WIDTH, CROSS_COLOR, SQUARE_SIZE, HEIGHT, WIDTH


class Board:
    def __init__(self):
        self.squares = np.zeros((ROWS, COLS))
        self.marked_squares = 0

    def final_state(self, show=False):
        """
            @return 0 if there is no win yet
            @return 1 if player 1 wins
            @return 2 if player 2 wins
        """
        # vertical wins
        for col in range(COLS):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show:
                    color = CIRCLE_COLOR if self.squares[0][col] == 2 else CROSS_COLOR
                    init_pos = (col * SQUARE_SIZE + SQUARE_SIZE // 2, 20)
                    final_pos = (col * SQUARE_SIZE + SQUARE_SIZE // 2, HEIGHT - 20)
                    pygame.draw.line(screen, color, init_pos, final_pos, LINE_WIDTH)
                return self.squares[0][col]

        # horizontal wins
        for row in range(ROWS):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show:
                    color = CIRCLE_COLOR if self.squares[row][0] == 2 else CROSS_COLOR
                    init_pos = (20, row * SQUARE_SIZE + SQUARE_SIZE // 2)
                    final_pos = (WIDTH - 20, row * SQUARE_SIZE + SQUARE_SIZE // 2)
                    pygame.draw.line(screen, color, init_pos, final_pos, LINE_WIDTH)
                return self.squares[row][0]

        # desc diagonal wins (Haut Gauche -> Bas Droite)
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show:
                color = CIRCLE_COLOR if self.squares[1][1] == 2 else CROSS_COLOR
                init_pos = (20, 20)
                final_pos = (WIDTH - 20, HEIGHT - 20)
                pygame.draw.line(screen, color, init_pos, final_pos, LINE_WIDTH)
            return self.squares[0][0]

        # asc diagonal wins (Bas Gauche -> Haut Droite) - CORRIGÉ
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            if show:
                color = CIRCLE_COLOR if self.squares[1][1] == 2 else CROSS_COLOR
                init_pos = (20, HEIGHT - 20)
                final_pos = (WIDTH - 20, 20)  # Correction de la coordonnée Y ici
                pygame.draw.line(screen, color, init_pos, final_pos, LINE_WIDTH)
            return self.squares[1][1]

        return 0

    def mark_sqr(self, row, col, player):
        self.squares[row][col] = player
        self.marked_squares += 1

    def empty_sqr(self, row, col):
        return self.squares[row][col] == 0

    def get_empty_squares(self):
        empty_sqrs = []
        for row in range(ROWS):
            for col in range(COLS):
                if self.empty_sqr(row, col):
                    empty_sqrs.append((row, col))
        return empty_sqrs

    def is_full(self):
        return self.marked_squares == 9

    def is_empty(self):
        return self.marked_squares == 0