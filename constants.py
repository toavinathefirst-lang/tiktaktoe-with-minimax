import pygame

WIDTH = 600
HEIGHT = 600

ROWS = 3
COLS = 3

SQUARE_SIZE = WIDTH // COLS
LINE_WIDTH = 15

# COLORS
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)

# On initialise l'écran ici pour que tout le monde puisse le partager
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))  # Corrigé : set_mode au lieu de set_set_mode