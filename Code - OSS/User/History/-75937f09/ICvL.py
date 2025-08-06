class HTMLNode:
    def __init__(self, tag, value, children, props):
        """
        Initialise a HTMLNode instance.

        Args:
            tag (string): string representing the HTML tag name (e.g. "p", "a", "h1", etc.)
            value (string): string representing the value of the HTML tag
            children (list): list of HTMLNode objects representing the children of this node
            props (dictionary): dictionary of key-value pairs representing the attributes of the HTML tag
        """
        self.tag = tag
        self.value = value
        self.children = children
