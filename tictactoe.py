import sys
import pygame
from classes.Game import Game

from constants import screen, BG_COLOR, SQUARE_SIZE

screen.fill(BG_COLOR)
pygame.display.set_caption("Tic Tac Toe AI")


def main():
    game = Game()
    board =game.board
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

                if board.empty_sqr(row,col):
                    game.board.mark_sqr(row,col,game.player)
                    game.draw_fig(row,col)
                    game.next_turn()
                    print(board.squares)

        pygame.display.update()


main()