import pytest
from src.chess.board import Board
from src.chess.pieces.bishop import Bishop

@pytest.fixture
def empty_board():
    return Board()

def test_bishop_initialisation():
    b = Bishop("black", "f1")
    assert b.colour == "black"
    assert b.square == "f1"

def test_legal_moves(empty_board):

