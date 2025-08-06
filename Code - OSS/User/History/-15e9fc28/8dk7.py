from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        if children is None or children == []:
            raise ValueError("ParentNode must have non-empty children")
        super().__init__(tag, children, props)
    
    def to_html(self):
        if not self.tag:
            raise ValueError("node has no tag")
        if not self.children:
            raise ValueError("node has no children")
        copy = self.children.copy()
        result = ""
        counter = 0
        for child in copy:


            counter += 1
        
        