from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        if value is None or value == "":
            raise ValueError("LeafNode must have a non-empty value")
        super().__init__(tag, children, props)
        