import pytest
from src.chess.board import Board
from src.chess.pieces.pawn import Pawn
from src.chess.pieces.rook import Rook
from src.chess.pieces.knight import Knight
from src.chess.pieces.queen import Queen
from src.chess.pieces.king import King
from src.chess.pieces.bishop import Bishop

@pytest.fixture
def empty_board():
    return Board()

def test_setup_board(empty_board):
    empty_board.setup_board()
    assert empty_board.position == [[Rook("black", "a8"), Knight("black", "b8"), Bishop("black", "c8"), Queen("black", "d8"), 
             King("black", "e8"), Bishop("black", "f8"), Knight("black", "g8"), Rook("black", "h8")],
            [Pawn("black", f"{letter}7") for letter in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Pawn("white", f"{letter}2") for letter in "abcdefgh"],
            [Rook("white", "a1"), Knight("white", "b1"), Bishop("white", "c1"), Queen("white", "d1"), 
             King("white", "e1"), Bishop("white", "f1"), Knight("white", "g1"), Rook("white", "h1")]]
    