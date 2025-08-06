from string import ascii_lowercase, digits
from chess.board import Board

def main():
    new_board = Board()
    new_board.display()
    VALID_SQUARES = [f"{file}{rank}" for file in ascii_lowercase[:8] for rank in digits[1:9]]
    print(VALID_SQUARES)


if __name__ == "__main__":
    main()