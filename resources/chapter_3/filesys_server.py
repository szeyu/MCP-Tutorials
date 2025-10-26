"""
===============================================================================
📘 MCP Tutorial — File System Resources and Tools
===============================================================================

🎯 Goal:
Show how MCP Resources and Tools work for file system operations.
Demonstrate parameterized resources and tools side-by-side.

Features:
- Read files by name
- List directory contents
- Both resource and tool versions

------------------------------------------------------------------------------
Concept Summary
------------------------------------------------------------------------------
- @mcp.resource("file://documents/{name}") & @mcp.resource("dir://{dirpath}")
    • Parameterized resources with dynamic fields
    • Acts as data — not directly callable by AI agents

- @mcp.tool()
    • Defines executable actions for agents ✅
    • Tools internally call resources to get data

------------------------------------------------------------------------------
Functions:
------------------------------------------------------------------------------
📦 Resources:
    - read_document_resource(name)  → File reader
    - list_directory_resource(dirpath)  → Directory lister

🔧 Tools (agents can use):
    - read_document_tool(name)  → Agents can read files
    - list_directory(dirpath)  → Agents can explore directories

===============================================================================
"""

from mcp.server.fastmcp import FastMCP

# ----------------------------------------------------------------------------
# Initialize MCP server
# ----------------------------------------------------------------------------
mcp = FastMCP(name="Dynamic File System Tutorial")

# ----------------------------------------------------------------------------
# SECTION 1: Parameterized Resource Example
# ----------------------------------------------------------------------------
@mcp.resource("file://documents/{name}")
def read_document_resource(name: str) -> dict:
    """
    📦 RESOURCE: file://documents/{name}

    Demonstrates how to define a parameterized resource
    where {name} acts as a variable part of the URI.

    Example:
        URI → file://documents/README.md
        → name = "README.md"

    Returns:
        dict containing the file path and its content.
    """
    from pathlib import Path
    print(f"[RESOURCE] Reading from resource URI: file://documents/{name}")

    file_path = Path(name)
    if not file_path.exists():
        return {
            "error": f"❌ Document '{name}' not found in {Path.cwd()}",
            "path": str(file_path),
        }

    if not file_path.is_file():
        return {
            "error": f"⚠️ '{name}' is not a file",
            "path": str(file_path),
        }

    content = file_path.read_text(encoding="utf-8")
    return {
        "path": str(file_path.resolve()),
        "length": len(content),
        "preview": content[:200],  # preview first 200 chars
        "content": content,
    }

# ----------------------------------------------------------------------------
# SECTION 2: Tool that USES the Resource Internally
# ----------------------------------------------------------------------------
@mcp.tool()
def read_document_tool(name: str) -> str:
    """
    🔧 TOOL: read_document_tool(name)

    Agents can call this tool. Internally, it calls the
    `read_document_resource(name)` resource to get the data.

    Args:
        name (str): The file name (e.g., 'README.md')

    Returns:
        str: File content or an error message
    """
    print(f"[TOOL] Agent asked to read document: {name}")

    # Internally call the resource
    result = read_document_resource(name)

    if "error" in result:
        return result["error"]

    print(f"[TOOL] Successfully retrieved content of length {result['length']}")
    return result["content"]

# ----------------------------------------------------------------------------
# SECTION 3: Directory Listing Resource
# ----------------------------------------------------------------------------
@mcp.resource("dir://{dirpath}")
def list_directory_resource(dirpath: str) -> str:
    """
    📦 RESOURCE: dir://{dirpath}
    
    Lists directory contents (RESOURCE version).
    Returns directory contents as data.
    
    Example:
        URI → dir://resources/
        → dirpath = "resources/"
    
    Returns:
        Formatted directory listing
    """
    try:
        from pathlib import Path
        
        path = Path(dirpath)
        if not path.is_absolute():
            path = Path.cwd() / path
        
        print(f"[RESOURCE] Listing directory: {path}")
        
        if not path.exists():
            return f"Directory '{dirpath}' does not exist"
        if not path.is_dir():
            return f"'{dirpath}' is not a directory"
        
        items = []
        for item in sorted(path.iterdir()):
            if item.is_dir():
                items.append(f"📁 {item.name}/")
            else:
                size = item.stat().st_size
                items.append(f"📄 {item.name} ({size} bytes)")
        
        return "\n".join(items) if items else "Directory is empty"
        
    except PermissionError:
        return f"Permission denied accessing '{dirpath}'"
    except Exception as e:
        return f"Error: {str(e)}"


# ----------------------------------------------------------------------------
# SECTION 4: Directory Listing Tool
# ----------------------------------------------------------------------------
@mcp.tool()
def list_directory(dirpath: str) -> str:
    """
    🔧 TOOL: list_directory(dirpath)
    
    Lists the contents of a directory.
    Agents can call this to explore the file system.
    
    Args:
        dirpath (str): The directory path to list
    
    Returns:
        Formatted directory contents
    
    Example:
        list_directory("resources/chapter_3")
        → Lists all files in that directory
    """
    print(f"[TOOL] Agent listing directory: {dirpath}")
    
    # Use the resource internally
    result = list_directory_resource(dirpath)
    return result


# ----------------------------------------------------------------------------
# SECTION 5: Main entrypoint (run the server)
# ----------------------------------------------------------------------------
if __name__ == "__main__":
    import os

    os.system("fuser -k 8000/tcp")

    print("=" * 80)
    print("🚀 MCP File System Server — Resources and Tools")
    print("=" * 80)
    print()
    print("📦 RESOURCES (@mcp.resource):")
    print("   1. file://documents/{name}")
    print("      - Function: read_document_resource(name)")
    print("      - Example: file://documents/README.md")
    print("   2. dir://{dirpath}")
    print("      - Function: list_directory_resource(dirpath)")
    print("      - Example: dir://resources/")
    print("   - ❌ Agents CANNOT call these directly")
    print("   - ✅ MCP clients can list or fetch these URIs")
    print()
    print("🔧 TOOLS (@mcp.tool) - Agents CAN use these:")
    print("   1. read_document_tool(name)")
    print("      - Agents can read files")
    print("   2. list_directory(dirpath)")
    print("      - Agents can explore directories")
    print()
    print("🌐 Server running on: http://127.0.0.1:8000/mcp")
    print("=" * 80)
    print()

    # Start the MCP server
    mcp.run(transport="streamable-http")
