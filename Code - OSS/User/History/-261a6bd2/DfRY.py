# chess/pieces/__init__.py
from .pawn   import Pawn
from .rook   import Rook
from .knight import Knight
from .queen  import Queen
from .king   import King
from .bishop import Bishop

__all__ = ["Pawn", "Rook", "Knight", "Queen", "King", "Bishop"]