import pytest
from src.chess.pieces.bishop import Bishop

def test_king_initialisation():
    b = King("white", "f1")
    assert b.colour == "black"
    assert b.square == "f1"

