import unittest

from leafnode import LeafNode
from parentnode import ParentNode

class TestHTMLNodes(unittest.TestCase):
    def setUp(self):
        """Sets up node objects for testing"""
        self.leaf_node1 = LeafNode("b", "Bold text")
        self.leaf_node2 = LeafNode(None, "Normal text")
        self.leaf_node3 = LeafNode("i", "italic text")
        self.leaf_node4 = LeafNode(None, "Normal text")
        
        self.parent_node = ParentNode(
            "p",
            [
                self.leaf_node1,
                self.leaf_node2,
                self.leaf_node3,
                self.leaf_node4,
            ],
        )

    def test_to_html_valid(self):
        # Test with valid ParentNode
        expected_html = "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>"
        self.assertEqual(self.parent_node.to_html(), expected_html)

    def test_to_html_no_tag(self):
        # Test if tag is None (should raise ValueError)
        invalid_node = ParentNode(
            None,
            [
                self.leaf_node1,
                self.leaf_node2,
            ],
        )
        with self.assertRaises(ValueError) as context:
            invalid_node.to_html()
        self.assertEqual(str(context.exception), "ParentNode must have a tag.")

    def test_to_html_no_children(self):
        # Test if no children are provided (should raise ValueError)
        invalid_node = ParentNode("p", [])
        with self.assertRaises(ValueError) as context:
            invalid_node.to_html()
        self.assertEqual(str(context.exception), "ParentNode must have at least one child.")

    def test_nested_parent_nodes(self):
        # Test with nested ParentNode
        nested_node = ParentNode(
            "div",
            [
                self.parent_node,
                LeafNode("span", "More text"),
            ],
        )
        expected_html = "<div><p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p><span>More text</span></div>"
        self.assertEqual(nested_node.to_html(), expected_html)

if __name__ == "__main__":
    unittest.main()