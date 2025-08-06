import unittest
from htmlnode import HTMLNode
from leafnode import LeafNode  # Assuming LeafNode is defined in a separate file named leafnode.py

class TestLeafNode(unittest.TestCase):
    """Unit tests for the LeafNode class."""

    def setUp(self) -> None:
        """Sets up instances of LeafNode for testing."""
        self.leaf1 = LeafNode("Hello, World!")
        self.leaf2 = LeafNode("")  # An empty value

    def test_initialization(self) -> None:
        """Tests if the LeafNode instance is initialized correctly."""
        self.assertEqual(self.leaf1.value, "Hello, World!")
        self.assertIsNone(self.leaf1.tag)  # Since LeafNode does not set tag by default
        self.assertIsNone(self.leaf1.children)
        self.assertIsNone(self.leaf1.props)

    def test_to_html_with_value(self) -> None:
        """Tests the to_html method when a valid value is provided."""
        self.leaf1.tag = "p"
        expected_html = "<p>Hello, World!</p>"
        self.assertEqual(self.leaf1.to_html(), expected_html)

    def test_to_html_without_value(self) -> None:
        """Tests the to_html method when an empty value is provided, expecting a ValueError."""
        with self.assertRaises(ValueError):
            self.leaf2.to_html()

    def test_to_html_without_tag(self) -> None:
        """Tests the to_html method when no tag is provided."""
        expected_html = "Hello, World!"
        self.assertEqual(self.leaf1.to_html(), expected_html)

if __name__ == '__main__':
    unittest.main()