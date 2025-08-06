from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, value):
        """Initialise a LeafNode object, inherits from HTMLNode"""
        super().__init__(tag, value, None, props)
        
    def to_html(self):
        if not self.value:
            raise ValueError
        if self.tag:
            return f"<{self.tag}>{self.value}</{self.tag}>"
        else:
            return value