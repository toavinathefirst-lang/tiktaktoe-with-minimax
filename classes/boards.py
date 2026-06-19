import pygame
import numpy as np
from constants import ROWS, COLS

class Board:
    def __init__(self):
        # Corrigé : Ajout des parenthèses autour de ROWS, COLS
        self.squares = np.zeros((ROWS, COLS))
        self.empty_squares = self.squares
        self.marked_squares = 0
    def final_state(self):
        """
            @return 0 if there is no win yet
            @return 1 if player 1 wins
            @return 2 if player 2 wins
        """

        #vertical wins
        for col in range(COLS):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                return self.squares[0][col]

        # horizontal wins
        for row in range(ROWS):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                return self.squares[row][0]
        #desc diagonal wins
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            return self.squares[0][0]
        #asc diagonal wins
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            return self.squares[1][1]

        return 0
    def mark_sqr(self,row,col,player):
        self.squares[row][col] = player
        self.marked_squares = (self.marked_squares +1)
    def empty_sqr(self,row,col):
        return self.squares[row][col] == 0
    def get_empty_squares(self):
        empty_sqrs = []
        for row in range(ROWS):
            for col in range(COLS):
                if self.empty_sqr(row,col):
                    empty_sqrs.append((row,col))
        return empty_sqrs
    def is_full(self):
        return self.marked_squares == 9

    def is_empty(self):
        return self.marked_squares == 0
