import pygame
from classes.boards import Board
from constants import *

class Game:
    def __init__(self):
        self.board = Board()
        #self.ai =AI()
        self.player =1  #1-cross #2-circles
        self.gamemode ="pvp" #pvp or ai
        self.running =True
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
    def next_turn(self):
        self.player = self.player %2 + 1
    def draw_fig(self,row,col):
        if self.player == 1:
            #desc line
            start_desc = (col*SQUARE_SIZE+ OFFSET, row*SQUARE_SIZE+OFFSET)
            end_desc = (col * SQUARE_SIZE + SQUARE_SIZE - OFFSET, row * SQUARE_SIZE +SQUARE_SIZE - OFFSET)
            pygame.draw.line(screen, CROSS_COLOR,start_desc,end_desc,CROSS_WIDTH)
            #ascending_line
            start_asc = (col * SQUARE_SIZE + OFFSET, row * SQUARE_SIZE+SQUARE_SIZE - OFFSET)
            end_asc = (col * SQUARE_SIZE + SQUARE_SIZE - OFFSET, row * SQUARE_SIZE  + OFFSET)
            pygame.draw.line(screen, CROSS_COLOR, start_asc, end_asc, CROSS_WIDTH)
            pass
        elif self.player == 2:
            #draw circle
            center=(col*SQUARE_SIZE + SQUARE_SIZE//2,row*SQUARE_SIZE + SQUARE_SIZE//2)
            pygame.draw.circle(screen,CIRCLE_COLOR,center,RADIUS,CIRCLE_WIDTH)