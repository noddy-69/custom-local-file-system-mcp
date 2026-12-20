from fastmcp import FastMCP
import os

mcp = FastMCP('File System')

@mcp.tool()
def write_file(file_path: str, content: str):
    """Write content to a file."""
    with open(file_path, 'w') as f:
        f.write(content)
    return f"Content written to {file_path}"

@mcp.tool()
def edit_file(file_path: str, new_content: str):
    """Edit content of a file."""
    if not os.path.exists(file_path):
        return f"File {file_path} does not exist."
    with open(file_path, 'w') as f:
        f.write(new_content)
    return f"Content of {file_path} updated."

@mcp.tool()
def read_file(file_path: str):
    """Read content from a file."""
    if not os.path.exists(file_path):
        return f"File {file_path} does not exist."
    with open(file_path, 'r') as f:
        content = f.read()
    return content

@mcp.tool()
def delete_file(file_path: str):
    """Delete a file."""
    if not os.path.exists(file_path):
        return f"File {file_path} does not exist."
    os.remove(file_path)
    return f"File {file_path} deleted."

@mcp.tool()
def list_files(directory_path: str):
    """List all files in a directory."""
    if not os.path.exists(directory_path):
        return f"Directory {directory_path} does not exist."
    if not os.path.isdir(directory_path):
        return f"{directory_path} is not a directory."
    files = os.listdir(directory_path)
    return files

@mcp.tool()
def move_file(source_path: str, destination_path: str):
    """Move a file from source to destination."""
    if not os.path.exists(source_path):
        return f"Source file {source_path} does not exist."
    os.rename(source_path, destination_path)
    return f"File moved from {source_path} to {destination_path}"

@mcp.tool()
def copy_file(source_path: str, destination_path: str):
    """Copy a file from source to destination."""
    if not os.path.exists(source_path):
        return f"Source file {source_path} does not exist."
    with open(source_path, 'rb') as src_file:
        with open(destination_path, 'wb') as dest_file:
            dest_file.write(src_file.read())
    return f"File copied from {source_path} to {destination_path}"

if __name__ == "__main__":
    mcp.run()