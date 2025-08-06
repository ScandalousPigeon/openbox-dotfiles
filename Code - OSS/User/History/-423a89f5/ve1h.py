import pytest
from src.chess.pieces.bishop import Bishop

def test_bishop_initialisation():
    b = Bishop("black", "f1")
    assert b.colour == "black"
    assert b.square == "f1"

