"""
===============================================================================
📘 MCP Tutorial — Network Interface Information
===============================================================================

🎯 Goal:
Show how MCP Resources and Tools work for network interface data.
Demonstrate resource vs tool patterns for network monitoring.

------------------------------------------------------------------------------
Concept Summary
------------------------------------------------------------------------------
- @mcp.resource("network://info")
    • Defines a network info resource
    • Returns network interfaces and connections
    • Not directly callable by AI agents

- @mcp.tool()
    • Defines executable actions
    • AI agents CAN call this ✅
    • Returns network info for agents

------------------------------------------------------------------------------
Functions:
------------------------------------------------------------------------------
📦 Resource: get_network_info_resource()
    → Returns network interfaces as resource
🔧 Tool: get_network_info()
    → Returns network interfaces for agents

===============================================================================
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="Network Info Demo")

@mcp.resource("network://info")
def get_network_info_resource() -> str:
    """Get network interface info (RESOURCE version).
    
    RESOURCE - agents CANNOT call this.
    """
    try:
        import psutil
        import json
        
        print("[RESOURCE] Reading network info...")
        
        interfaces = {}
        for interface, addrs in psutil.net_if_addrs().items():
            interfaces[interface] = []
            for addr in addrs:
                interfaces[interface].append({
                    "family": str(addr.family),
                    "address": addr.address,
                    "netmask": addr.netmask,
                    "broadcast": addr.broadcast
                })
        
        return json.dumps({
            "interfaces": interfaces,
            "connections": len(psutil.net_connections())
        }, indent=2)
        
    except ImportError:
        return json.dumps({"error": "psutil not available", "install": "pip install psutil"}, indent=2)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
def get_network_info() -> str:
    """Get network interface information.
    
    TOOL - agents CAN call this! ✅
    """
    try:
        import psutil
        import json
        
        print("[TOOL] Agent requested network info...")
        
        interfaces = {}
        for interface, addrs in psutil.net_if_addrs().items():
            interfaces[interface] = []
            for addr in addrs:
                interfaces[interface].append({
                    "family": str(addr.family),
                    "address": addr.address,
                    "netmask": addr.netmask,
                    "broadcast": addr.broadcast
                })
        
        return json.dumps({
            "interfaces": interfaces,
            "connections": len(psutil.net_connections())
        }, indent=2)
        
    except ImportError:
        return json.dumps({"error": "psutil not available", "install": "pip install psutil"}, indent=2)
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    import os
    os.system("fuser -k 8000/tcp")
    
    print("=" * 70)
    print("Network Info Demo - Resource and Tool")
    print("=" * 70)
    print("📦 Resource: get_network_info_resource() - agents CAN'T use")
    print("🔧 Tool: get_network_info() - agents CAN use")
    print("🌐 Server: http://127.0.0.1:8000/mcp")
    print("=" * 70)
    print()
    
    mcp.run(transport="streamable-http")

