import pygame
import numpy as np
from constants import ROWS, COLS

class Board:
    def __init__(self):
        # Corrigé : Ajout des parenthèses autour de ROWS, COLS
        self.squares = np.zeros((ROWS, COLS))
        print(self.squares)