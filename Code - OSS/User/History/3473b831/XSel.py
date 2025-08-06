import pytest
from src.chess.pieces.king import King

def test_king_initialisation():
    k = King("white", "e1")
    assert k.colour == "white"
    assert k.square == "e1"

def test_legal_moves():
    k = King("white, e4")
    legal = k.legal_moves()
    assert sorted(legal) == sorted(["e5", "f5", "d5", "d4", "d3", "e3", "f3", "f4"])
    