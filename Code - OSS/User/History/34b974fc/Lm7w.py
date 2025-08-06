import pytest
from src.chess.board import Board
from src.chess.pieces.bishop import Queen

@pytest.fixture
def empty_board():
    return Board()

@pytest.fixture
def starting_board():
    new_board = Board()
    new_board.setup_board()
    return new_board

def test_queen_initialisation():
    q = Queen("black", "d5")
    assert q.colour == "black"
    assert q.square == "d5"

def test_legal_moves_empty_board(empty_board):
    q = Queen("white", "a1")
    legal = q.legal_moves(empty_board)
    assert legal == sorted(["Qa2", "Qa3", "Qa4", "Qa5", "Qa6", "Qa7", "Qa8",
                            "Qb1", "Qc1", "Qd1", "Qe1", "Qf1", "Qg1", "Qh1",
                            "Qb2", "Qc3", "Qd4", "Qe5", "Qf6", "Qg7", "Qh8"])
