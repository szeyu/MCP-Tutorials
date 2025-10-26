"""
===============================================================================
📘 MCP Tutorial — System Status Monitoring
===============================================================================

🎯 Goal:
Show how MCP Resources and Tools work for system monitoring.
Compare resource vs tool versions side-by-side.

------------------------------------------------------------------------------
Concept Summary
------------------------------------------------------------------------------
- @mcp.resource("system://status")
    • Defines a *system status resource*
    • Returns CPU, memory, disk usage data
    • Not directly callable by AI agents

- @mcp.tool()
    • Defines executable actions
    • AI agents CAN call this ✅
    • Returns system information agents can use

------------------------------------------------------------------------------
Functions:
------------------------------------------------------------------------------
📦 Resource: get_system_status_resource()
    → Returns system status data as resource
🔧 Tool: get_system_status()
    → Returns system status data for agents

===============================================================================
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="System Status Demo")

@mcp.resource("system://status")
def get_system_status_resource() -> str:
    """Get system status (RESOURCE version).
    
    This is a RESOURCE - agents CANNOT call this!
    Only MCP clients can list/read this.
    """
    try:
        import psutil
        import platform
        import json
        from datetime import datetime
        
        print("[RESOURCE] Reading system status...")
        
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        status = {
            "timestamp": datetime.now().isoformat(),
            "system": {
                "platform": platform.platform(),
                "python_version": platform.python_version(),
                "cpu_count": psutil.cpu_count(),
            },
            "resources": {
                "cpu_usage_percent": cpu_percent,
                "memory_total_gb": round(memory.total / (1024**3), 2),
                "memory_used_percent": memory.percent,
                "disk_total_gb": round(disk.total / (1024**3), 2),
                "disk_used_percent": round((disk.used / disk.total) * 100, 2),
            },
            "processes": {
                "total_processes": len(psutil.pids()),
                "current_process_memory_mb": round(psutil.Process().memory_info().rss / (1024**2), 2),
            }
        }
        
        return json.dumps(status, indent=2)
        
    except ImportError:
        return json.dumps({"error": "psutil not available", "install": "pip install psutil"}, indent=2)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
def get_system_status() -> str:
    """Get current system status and resource usage.
    
    This is a TOOL - agents CAN call this! ✅
    
    Returns:
        JSON string with system information
    """
    try:
        import psutil
        import platform
        import json
        from datetime import datetime
        
        print("[TOOL] Agent requested system status...")
        
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        status = {
            "timestamp": datetime.now().isoformat(),
            "system": {
                "platform": platform.platform(),
                "python_version": platform.python_version(),
                "cpu_count": psutil.cpu_count(),
            },
            "resources": {
                "cpu_usage_percent": cpu_percent,
                "memory_total_gb": round(memory.total / (1024**3), 2),
                "memory_used_percent": memory.percent,
                "disk_total_gb": round(disk.total / (1024**3), 2),
                "disk_used_percent": round((disk.used / disk.total) * 100, 2),
            },
            "processes": {
                "total_processes": len(psutil.pids()),
                "current_process_memory_mb": round(psutil.Process().memory_info().rss / (1024**2), 2),
            }
        }
        
        return json.dumps(status, indent=2)
        
    except ImportError:
        return json.dumps({"error": "psutil not available", "install": "pip install psutil"}, indent=2)
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    import os
    os.system("fuser -k 8000/tcp")
    
    print("=" * 70)
    print("System Status Demo - Resource and Tool")
    print("=" * 70)
    print("📦 Resource: get_system_status_resource() - agents CAN'T use")
    print("🔧 Tool: get_system_status() - agents CAN use")
    print("🌐 Server: http://127.0.0.1:8000/mcp")
    print("=" * 70)
    print()
    
    mcp.run(transport="streamable-http")

