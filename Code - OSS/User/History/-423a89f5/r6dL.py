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
    assert empty_board == [[None for column in range(8)] for row in range(8)]