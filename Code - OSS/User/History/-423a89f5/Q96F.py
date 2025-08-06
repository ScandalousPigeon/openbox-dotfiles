import pytest
from src.chess.pieces.bishop import Bishop

def test_king_initialisation():
    k = King("white", "e1")
    assert k.colour == "white"
    assert k.square == "e1"