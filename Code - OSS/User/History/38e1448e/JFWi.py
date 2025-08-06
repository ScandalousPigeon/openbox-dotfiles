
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

import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    """
    Splits text according to delimiter.
    
    Takes a list of TextNodes and splits the text into parts,
    depending on what delimiter was specified. The text between
    the delimiters will be of the specified text_type, and the
    text outside will be of text_type "text".
    
    Args:
        old_nodes (list): a list of TextNode objects to be processed.
        delimiter (string): what delimiter to split the text to.
        text_type (string): what text_type the parts between delimiters should be.
    
    Returns:
        list: a list of new TextNode objects.
    """
    def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != text_type_text:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("Invalid markdown, formatted section not closed")
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], text_type_text))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_nodes)
    return new_nodes


def extract_markdown_images(text):
    """
    Matches a pattern ![some text](image)
    returns list of tuples containing (some text, image)
    """
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def extract_markdown_links(text):
    """
    Matches a pattern [some text](link)
    returns list of tuples containing (some text, link)
    """
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def split_nodes_image(old_nodes):
    """
    Splits lists of nodes [node1, node2, ...] into new nodes.

    Takes a list of TextNode objects, splits them according to a 
    pattern ![alt text](image), and returns a list of new TextNode 
    objects. TextNodes will be TextNode("content", text_type="text")
    if outside matched segments, and the matched patterns will become
    TextNode("alt text", text_type="image", "image").
    """
    new_nodes = []
    
    # Pattern to match markdown images
    pattern = r"(!\[[^\[\]]*\]\([^\(\)]*\))"
    
    for old_node in old_nodes:
        split_parts = re.split(pattern, old_node.text)
        
        part_index = 0
        for part in split_parts:
            if part:
                if not re.search(pattern, part):
                    new_nodes.append(TextNode(part, "text"))
                else:
                    extracted_image = extract_markdown_images(part)
                    new_nodes.append(TextNode(extracted_image[0][0], "image", extracted_image[0][1]))
            
    
    return new_nodes

def split_nodes_link(old_nodes):
    """
    Splits lists of nodes [node1, node2, ...] into new nodes.

    Takes a list of TextNode objects, splits them according to a 
    pattern [some text](link), and returns a list of new TextNode 
    objects. TextNodes will be TextNode("content", text_type="text")
    if outside matched segments, and the matched patterns will become
    TextNode("some text", text_type="link", "link").
    """
    new_nodes = []
    
    # Pattern to match [some text](link)
    pattern = r"(\[[^\[\]]*\]\([^\(\)]*\))"
    
    for old_node in old_nodes:
        split_parts = re.split(pattern, old_node.text)
        print(split_parts)
        
        for part in split_parts:
            if part:
                if not re.search(pattern, part):
                    new_nodes.append(TextNode(part, "text"))
                else:
                    extracted_image = extract_markdown_links(part)
                    new_nodes.append(TextNode(extracted_image[0][0], "link", extracted_image[0][1]))
    
    return new_nodes

def text_to_textnodes(text):
    """
    Takes a string and converts it to a list of TextNodes using the above functions.
    
    Args:
        text (string): the string to be converted.
    
    Returns:
        list: a list of new TextNode objects.
    """
    new_nodes = [TextNode(text, "text")]
    #new_nodes = split_nodes_delimiter(new_nodes, "**", "bold")
    new_nodes = split_nodes_delimiter(new_nodes, "*", "italics")
    new_nodes = split_nodes_delimiter(new_nodes, "`", "code")
    new_nodes = split_nodes_image(new_nodes)
    #new_nodes = split_nodes_link(new_nodes)
    return new_nodes


input = "This is **text** with an *italic* word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
print(text_to_textnodes(input))
list32 = [1, 2, 3, 4, 5, 6]
print(list32)