from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        if children is None or children == []:
            raise ValueError("ParentNode must have non-empty children")
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        if not self.tag:
            raise ValueError("ParentNode must have a tag")
        if not self.children:
            raise ValueError("ParentNode must have children")
        
        copy = self.children.copy()
        children_html = ""
        
        for child in copy:
            if isinstance(child, LeafNode):
                collected += child.to_html()
            else:
                collected += child.to_html(collected)

        return f"<{self.tag}>" + collected + f"</{self.tag}>"


            
        
        