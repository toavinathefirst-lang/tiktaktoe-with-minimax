import pygame

from classes.IA import AI
from classes.boards import Board
from constants import *

class Game:
    def __init__(self):
        self.board = Board()
        self.ai =AI()
        self.player =1  #1-cross #2-circles
        self.game_mode ="ai" #pvp or ai
        self.running =True
        self.show_lines()

    def make_move(self, row, col):
        if self.board.empty_sqr(row, col) and self.running:
            self.board.mark_sqr(row, col, self.player)
            self.draw_fig(row, col)

            # On vérifie si ce coup termine la partie
            if self.is_over():
                self.running = False
            else:
                # On ne passe au tour suivant que si la partie continue
                self.next_turn()
    def change_game_mode(self):
        self.game_mode ="ai" if self.game_mode == "pvp" else "pvp"
    @staticmethod
    def show_lines():
        #BG_FILL
        screen.fill(BG_COLOR)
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
    def reset(self):
        self.__init__()
    def is_over(self):
        return self.board.final_state(show=True) != 0 or self.board.is_full()