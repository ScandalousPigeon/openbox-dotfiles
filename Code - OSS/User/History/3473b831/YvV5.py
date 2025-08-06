import pytest
from src.chess.pieces.king import King

def test_king_initialisation():
    k = King("white", "e1")
    assert k.colour == "white"
    assert k.square == "e1"
    
    