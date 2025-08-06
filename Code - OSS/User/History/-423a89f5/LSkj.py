import pytest
from src.chess.board import Board
from src.chess.pieces.bishop import Bishop

@pytest.fixture
def empty_board():
    return Board()

@pytest.fixture
def starting_board():
    new_board = Board()
    new_board.setup_board()
    return new_board

def test_bishop_initialisation():
    b = Bishop("black", "f1")
    assert b.colour == "black"
    assert b.square == "f1"

def test_legal_moves(empty_board):
    b = Bishop("white", "f4")
    legal = b.legal_moves(empty_board)
    assert legal == sorted(["Be3", "Bd2", "Bc1", "Bg5", "Bh6", "Be5", "Bd6", "Bc7", "Bb8", "Bg3", "Bh2"])

def test_setup_board(empty_board):
    empty_board.setup_board()
    assert empty_board == [
            [Rook("black", "a8"), Knight("black", "b8"), Bishop("black", "c8"), Queen("black", "d8"), 
             King("black", "e8"), Bishop("black", "f8"), Knight("black", "g8"), Rook("black", "h8")],
            [Pawn("black", f"{letter}7") for letter in "abcdefgh"],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [Pawn("white", f"{letter}2") for letter in "abcdefgh"],
            [Rook("white", "a1"), Knight("white", "b1"), Bishop("white", "c1"), Queen("white", "d1"), 
             King("white", "e1"), Bishop("white", "f1"), Knight("white", "g1"), Rook("white", "h1")]
        ]