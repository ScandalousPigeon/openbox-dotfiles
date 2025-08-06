import os
import shutil
from functions import *

def delete_directory_contents(directory):
    if not os.path.exists(directory):
        raise FileNotFoundError(f"Directory '{directory}' does not exist")

    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        try:
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
                print(f"Removed directory: {item_path}")
            else:
                os.remove(item_path)
                print(f"Removed file: {item_path}")
        except Exception as e:
            print(f"Error deleting {item_path}: {e}")

def copy_and_move_contents(source, destination):
    if not os.path.exists(source):
        raise FileNotFoundError(f"Source directory '{source}' does not exist")

    if not os.path.exists(destination):
        os.makedirs(destination)
        print(f"Created destination directory: {destination}")

    delete_directory_contents(destination)

    for item in os.listdir(source):
        src_path = os.path.join(source, item)
        dest_path = os.path.join(destination, item)

        try:
            if os.path.isdir(src_path):
                shutil.copytree(src_path, dest_path)
                print(f"Copied directory: {src_path} to {dest_path}")
            else:
                shutil.copy2(src_path, dest_path)
                print(f"Copied file: {src_path} to {dest_path}")
        except Exception as e:
            print(f"Error copying {src_path}: {e}")


def generate_page(from_path, template_path, dest_path):
    """
    Generate an HTML page from a markdown file using a given template.
    
    Args:
        from_path (str): Path to the markdown file.
        template_path (str): Path to the template HTML file.
        dest_path (str): Path where the generated HTML file will be saved.
    """
    print(f"Generating page from '{from_path}' to '{dest_path}' using '{template_path}'.")

    # Read markdown content
    try:
        with open(from_path, "r") as file:
            content = file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Source file '{from_path}' does not exist")
    except Exception as e:
        raise Exception(f"Error reading source file '{from_path}': {e}")

    # Read template content
    try:
        with open(template_path, "r") as file:
            template_content = file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Template file '{template_path}' does not exist")
    except Exception as e:
        raise Exception(f"Error reading template file '{template_path}': {e}")

    # Extract title and remove it from content
    title = extract_title(content)
    content_without_title = "\n".join(content.split("\n")[1:]).strip()  # Removes the first line, assuming it's the title

    # Convert markdown to HTML
    content_html = markdown_to_html_node(content_without_title).to_html()

    # Replace placeholders in template
    new_content = template_content.replace("{{ Title }}", title)
    new_content = new_content.replace("{{ Content }}", content_html)

    # Write to destination
    try:
        with open(dest_path, "w") as file:
            file.write(new_content)
            print(f"Page written to '{dest_path}'")
    except Exception as e:
        raise Exception(f"Error writing to destination file '{dest_path}': {e}")


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    """
    Crawl every entry in the content directory and generate HTML pages.
    
    Args:
        dir_path_content (str): Path to the content directory containing markdown files.
        template_path (str): Path to the template HTML file.
        dest_dir_path (str): Path to the destination directory where HTML files will be generated.
    """
    # Iterate through all files and subdirectories in the content directory
    for root, dirs, files in os.walk(dir_path_content):
        # Calculate the relative path from the content directory
        relative_path = os.path.relpath(root, dir_path_content)
        
        # Create the corresponding directory structure in the destination directory
        dest_dir = os.path.join(dest_dir_path, relative_path)
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)

        # Iterate through each file in the current directory
        for file in files:
            if file.endswith(".md") and not file.startswith("."):
                # Construct the full path for the markdown file
                from_path = os.path.join(root, file)
                
                # Construct the destination path for the HTML file
                html_filename = os.path.splitext(file)[0] + ".html"
                dest_path = os.path.join(dest_dir, html_filename)

                # Generate the HTML page using the provided template
                try:
                    generate_page(from_path, template_path, dest_path)
                    print(f"Generated: {dest_path}")
                except Exception as e:
                    print(f"Error generating page for {from_path}: {e}")

