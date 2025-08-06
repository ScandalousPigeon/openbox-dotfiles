import re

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
def extract_markdown_links(text):
    """
    Matches a pattern [some text](link)
    returns list of tuples containing (some text, link)
    """
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def extract_markdown_images(text):
    """
    Matches a pattern ![some text](image)
    returns list of tuples containing (some text, image)
    """
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)    


def split_nodes_image(old_nodes):
    new_nodes = []
    
    # Pattern to match markdown images
    pattern = r"(!\[[^\[\]]*\]\([^\(\)]*\))"
    
    for old_node in old_nodes:
        split_parts = re.split(pattern, old_node.text)
        print(split_parts)
        # Iterate through the parts (split text) and images (matches)
        for part in split_parts:
            #print(part)
            if part:
                if not re.search(pattern, part):
                    new_nodes.append(TextNode(part, "text"))
                else:
                    extracted_image = extract_markdown_images(part)
                    new_nodes.append(TextNode(extracted_image[0][0], "image", extracted_image[0][1]))
    #print(new_nodes)
            
    
    return new_nodes



def split_nodes_link(old_nodes):
    new_nodes = []
    
    # Pattern to match [some text](link)
    pattern = r"(\[[^\[\]]*\]\([^\(\)]*\))"
    
    for old_node in old_nodes:
        split_parts = re.split(pattern, old_node.text)
        print(split_parts)
        # Iterate through the parts (split text) and images (matches)
        
        for part in split_parts:
            if part:
                if not re.search(pattern, part):
                    new_nodes.append(TextNode(part, "text"))
                else:
                    extracted_image = extract_markdown_links(part)
                    new_nodes.append(TextNode(extracted_image[0][0], "link", extracted_image[0][1]))
    #print(new_nodes)
    
    return new_nodes

test_one = [TextNode("This is link [alt text](https://example.com/image.png) in text", "text")]
test_one_point_five = [TextNode("Before the first image ![first](https://example.com/first.png) middle text ![second](https://example.com/second.png) end text", "text")]

test_two = [TextNode("Before the first link [first](https://example.com/first.png) middle text [second](https://example.com/second.png) end text", "text")]

e = split_nodes_link(test_two)
f = split_nodes_image(test_one_point_five)
print(e)
print(f)