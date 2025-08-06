import unittest
from grid import Grid
from window import Window

class Tests(unittest.TestCase):
    def setUp(self):
        self.window = Window(1000, 1000)
    def test_grid_create_cells(self):
        num_cols = 12
        num_rows = 10
        win = Window(900, 1000)
        m1 = Grid(0, 0, num_rows, num_cols, 10, 10, win)
        self.assertEqual(
            len(m1._cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._cells[0]),
            num_rows,
        )

if __name__ == "__main__":
    unittest.main()