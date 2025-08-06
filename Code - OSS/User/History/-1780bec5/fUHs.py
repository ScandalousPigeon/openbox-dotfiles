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
    n = Knight("white", "f3")
    legal = b.legal_moves(empty_board)
    assert legal == sorted(["Ng1", "Nh2", "Nh4", "Nd2", "Nd4", "Ne5", "Ng5", "Ne1"])
