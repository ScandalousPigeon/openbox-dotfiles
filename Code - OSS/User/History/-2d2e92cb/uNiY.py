from leafnode import LeafNode

class TextNode:
    
    def __init__(self, text: str, text_type: str, url=None):
        """
        Initialise a TextNode instance.

        Args:
            text (string): text content of the node
            text_type (string): type of text this node contains
            url (string, optional): url of the link or image, defaults to None
        """
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        """
        Only True if all properties are True.
        Properties are:
            self.text
            self.text_type
            self.url
        """
        if self.text == other.text:
            if self.text_type == other.text_type:
                if self.url == other.url:
                    return True
        return False

    def __repr__(self):
        """
        String representation of the current TextNode instance
        """
        return f"TextNode({self.text}, {self.text_type}, {self.url})"

def text_node_to_html_node(text_node: TextNode):
    """
    Function to convert a TextNode into a LeafNode.
    
    Args:
        text_node (TextNode): a TextNode object

    Returns:
        a LeafNode object
    """
    if text_node.text_type == "text":
        return LeafNode(value=text_node.text)
    if text_node.text_type == "bold":
        return LeafNode(tag="b", value=text_node.text)
    if text_node.text_type == "italic":
        return LeafNode(tag="i", value=text_node.text)
    if text_node.text_type == "code":
        return LeafNode(tag="code", value=text_node.text)
    if text_node.text_type == "link":
        return LeafNode(tag="a", value=text_node.text, props={"href": text_node.url})
    if text_node.text_type == "image":
        return LeafNode(tag="img", value="", props={"href": text_node.url, "alt": text_node.text})

    raise Exception("TextNode has an invalid type")