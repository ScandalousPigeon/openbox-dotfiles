import pytest
from src.chess.pieces.king import King

def test_king_initialisation():
    new_king = King("white", "e1")
    