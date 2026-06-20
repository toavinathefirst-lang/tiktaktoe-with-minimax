import sys
import pygame
from classes.Game import Game

from constants import screen, BG_COLOR, SQUARE_SIZE

screen.fill(BG_COLOR)
pygame.display.set_caption("Tic Tac Toe AI")


def main():
    game = Game()
    board =game.board
    ai=game.ai
#main loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                row=pos[1] // SQUARE_SIZE
                col=pos[0] // SQUARE_SIZE

                if board.empty_sqr(row,col) and game.running:
                    game.make_move(row,col)

                    if game.is_over():
                        game.running =False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    game.change_game_mode()
                if event.key == pygame.K_0:
                    game.ai.level =0
                if event.key == pygame.K_1:
                    game.ai.level =1
                if event.key == pygame.K_r:
                    game.reset()
                    board=game.board
                    ai=game.ai
        if game.game_mode =="ai" and game.player == ai.player and game.running:
            #update the screen
            pygame.display.update()

            #ai methods
            row,col =ai.eval(board)
            game.make_move(row,col)
        pygame.display.update()


main()