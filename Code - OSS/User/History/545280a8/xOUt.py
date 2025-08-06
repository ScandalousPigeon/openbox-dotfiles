import re

class TextNode:
    def __init__(self, text, type_, link=None):
        self.text = text
        self.type_ = type_
        self.link = link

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
        matches = re.findall(pattern, old_node.text)
        
        # Iterate through the parts (split text) and images (matches)
        part_index = 0
        for part in split_parts:
            if part:
                new_nodes.append(TextNode(part, "text"))
            
            # Add corresponding image node if there are matches left
            if part_index < len(matches):
                image_data = extract_markdown_images(matches[part_index])
                if image_data:
                    image_alt, image_link = image_data[0]
                    new_nodes.append(TextNode(image_alt, "image", image_link))
                part_index += 1
    
    return new_nodes

test_one = [TextNode("This is an image ![alt text](https://example.com/image.png) in text", "text")]
print(split_nodes_image(test_one))