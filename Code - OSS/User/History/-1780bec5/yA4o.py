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
    n = Knight("black", "f8")
    assert n.colour == "black"
    assert n.square == "f8"

def test_legal_moves_empty_board(empty_board):
    b = Bishop("white", "f4")
    legal = b.legal_moves(empty_board)
    assert legal == sorted(["Be3", "Bd2", "Bc1", "Bg5", "Bh6", "Be5", "Bd6", "Bc7", "Bb8", "Bg3", "Bh2"])
