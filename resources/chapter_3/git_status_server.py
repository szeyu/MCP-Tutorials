"""
===============================================================================
📘 MCP Tutorial — Git Repository Status
===============================================================================

🎯 Goal:
Show how MCP Resources and Tools work for git repository status.
Demonstrate resource vs tool patterns for version control.

------------------------------------------------------------------------------
Concept Summary
------------------------------------------------------------------------------
- @mcp.resource("git://status")
    • Defines a git status resource
    • Returns working directory status
    • Not directly callable by AI agents

- @mcp.tool()
    • Defines executable actions
    • AI agents CAN call this ✅
    • Returns git status for agents

------------------------------------------------------------------------------
Functions:
------------------------------------------------------------------------------
📦 Resource: get_git_status_resource()
    → Returns git status as resource
🔧 Tool: get_git_status()
    → Returns git status for agents

===============================================================================
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="Git Status Demo")

@mcp.resource("git://status")
def get_git_status_resource() -> str:
    """Get git status (RESOURCE version).
    
    RESOURCE - agents CANNOT call this.
    """
    try:
        import subprocess
        from pathlib import Path
        
        print("[RESOURCE] Reading git status...")
        
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, cwd=Path.cwd()
        )
        
        if result.returncode != 0:
            return "Not a git repository"
        
        status_lines = result.stdout.strip().split('\n')
        if not status_lines or status_lines == ['']:
            return "Working directory is clean"
        
        return "Git status:\n" + "\n".join(status_lines)
        
    except FileNotFoundError:
        return "Git is not installed"
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
def get_git_status() -> str:
    """Get current git status.
    
    TOOL - agents CAN call this! ✅
    """
    try:
        import subprocess
        from pathlib import Path
        
        print("[TOOL] Agent requested git status...")
        
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, cwd=Path.cwd()
        )
        
        if result.returncode != 0:
            return "Not a git repository"
        
        status_lines = result.stdout.strip().split('\n')
        if not status_lines or status_lines == ['']:
            return "Working directory is clean"
        
        return "Git status:\n" + "\n".join(status_lines)
        
    except FileNotFoundError:
        return "Git is not installed"
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    import os
    os.system("fuser -k 8000/tcp")
    
    print("=" * 70)
    print("Git Status Demo - Resource and Tool")
    print("=" * 70)
    print("📦 Resource: get_git_status_resource() - agents CAN'T use")
    print("🔧 Tool: get_git_status() - agents CAN use")
    print("🌐 Server: http://127.0.0.1:8000/mcp")
    print("=" * 70)
    print()
    
    mcp.run(transport="streamable-http")

