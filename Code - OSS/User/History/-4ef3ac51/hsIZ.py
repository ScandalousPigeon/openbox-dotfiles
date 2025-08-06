import pytest
from src.chess.board import Board
from src.chess.pieces.bishop import Rook

@pytest.fixture
def empty_board():
    return Board()

@pytest.fixture
def starting_board():
    new_board = Board()
    new_board.setup_board()
    return new_board

def test_rook_initialisation():
    r = Rook("black", "f2")
    assert r.colour == "black"
    assert r.square == "f2"

def test_legal_moves_empty_board(empty_board):
    r = Rook("white", "f4")
    legal = r.legal_moves(empty_board)
    assert legal == sorted(["Rf3", "Rf2", "Rf1", "Rf5", "Rf6", "Rf7", "Rf8", 
                            "Rg4", "Rh4", "Re4", "Rd4", "Rc4", "Rb4", "Ra4"])
