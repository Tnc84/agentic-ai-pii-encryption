
import mcp
from mcp.server.mcpserver import MCPServer

print("mcp", mcp.__version__ if hasattr(mcp, "__version__") else dir(mcp)[:20])
print("MCPServer", MCPServer)
