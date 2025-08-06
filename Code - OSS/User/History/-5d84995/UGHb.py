from htmlnode import TextNode
from directory_manipulation import *

def main():
    dummy = TextNode("The Infinite Pigeon Theorem", "bold", "https://xmxx.com")
    print(dummy)

    source_path = ""
    destination_path = ""
    copy_and_move_contents(source_path, destination_path)

if __name__ == "__main__":
    main()


