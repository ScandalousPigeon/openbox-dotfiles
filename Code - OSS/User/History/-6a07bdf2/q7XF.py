import unittest

from textnode import TextNode


class TestTextNode(unittest.TestCase):

    def test_eq(self):
        """Tests if the __eq__ method is working as intended"""
        node = TextNode("This is a text node", "bold")
        node2 = TextNode("This is a text node", "bold")
        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        """Tests __eq__ if url arg is not defaulted to None"""
        node = TextNode("Testing...", "italics", "https://google.com")
        node2 = TextNode("Testing...", "italics", "https://google.com")
        self.assertEqual(node, node2)
    
    def test_repr(self):
        """Tests if the __repr__ method is working as intended"""
        node = TextNode("Hello world", "underline", "https://fakewebsite.org")
        expected_repr = "TextNode("Hello world", "underline", "https://fakewebsite.org")"
        result = node.__repr__()
        self.assertEqual(result, expected_repr)


if __name__ == "__main__":
    unittest.main()