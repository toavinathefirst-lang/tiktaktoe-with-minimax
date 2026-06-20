import copy
import random

import pygame

from classes.boards import Board


class AI:
    def __init__(self,level=1,player=2):
        self.level = level
        self.player = player
    @staticmethod
    def random_choice(self,board = Board()):
        empty_square = board.get_empty_squares()
        index=random.randrange(0,len(empty_square))

        return empty_square[index] #(row,com)
    def minimax(self,board,maximizing):
        #terminal case
        case = board.final_state()

        #player 1 wins
        if case == 1:
            return 1,None #eval,move

        #player 2 wins
        if case == 2:
            return -1,None

        elif board.is_full():
            return 0,None

        if maximizing:
            max_eval = -100
            best_move = None
            empty_square = board.get_empty_squares()

            for row, col in empty_square:
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row,col,1)
                eval = self.minimax(temp_board, False)[0]
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)

            return max_eval,best_move

        elif not maximizing:
            min_eval = 100
            best_move = None
            empty_square = board.get_empty_squares()

            for row,col in empty_square:
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row,col,self.player)
                eval = self.minimax(temp_board,True)[0]
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row,col)
            return min_eval,best_move

    def eval(self, main_board):
        # Si le jeu est déjà fini, l'IA n'a pas besoin de jouer
        if main_board.final_state() != 0 or main_board.is_full():
            return None  # Ou gère la fin de partie dans ton algo principal

        evaluation, move = self.minimax(main_board, False)

        print(f"Ai has chosen to mark a square in pos {move} with an eval of {evaluation}")
        return move  # move est déjà un tuple (row, col)
