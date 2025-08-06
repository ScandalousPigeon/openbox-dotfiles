def text_to_textnodes(text):
    """
    Takes a string and converts it to a list of TextNodes using the above functions.
    
    Args:
        text (string): the string to be converted.
    
    Returns:
        list: a list of new TextNode objects.
    """
    new_nodes = [TextNode(text, "text")]
    new_nodes = split_nodes_delimiter(new_nodes, "**", "bold")
    new_nodes = split_nodes_delimiter(new_nodes, "*", "italics")
    new_nodes = split_nodes_delimiter(new_nodes, "`", "code")
    new_nodes = split_nodes_image(new_nodes)
    new_nodes = split_nodes_link(new_nodes)
    return new_nodes


input = "This is **text** with an *italic* word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
print(text_to_textnodes(input))