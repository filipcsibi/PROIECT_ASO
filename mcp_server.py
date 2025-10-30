#!/usr/bin/env python3
import sys
from pathlib import Path
from mcp.server import FastMCP
from config.get_config import cfg

MANAGED_DIR = Path.home() / "proiect-aso" / "managed_fs"
mcp = FastMCP(cfg.MCP.NAME)

@mcp.tool()
def get_file_content(file_path: str) -> str:
    """
    Read and return the content of a file from the managed filesystem.
    
    Args:
        file_path: Relative path to the file from the managed directory
        
    Returns:
        File content as string
    """
    try:
        full_path = MANAGED_DIR / file_path
        full_path = full_path.resolve()
        
        if not str(full_path).startswith(str(MANAGED_DIR.resolve())):
            return f"Error: Access denied - path outside managed directory"
        
        if not full_path.exists():
            return f"Error: File '{file_path}' not found"
        
        if not full_path.is_file():
            return f"Error: '{file_path}' is not a file"
        
        with open(full_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    except PermissionError:
        return f"Error: Permission denied for '{file_path}'"
    except Exception as e:
        return f"Error reading file: {str(e)}"


@mcp.tool()
def list_directory(dir_path: str = ".") -> list[str]:
    """
    List contents of a directory in the managed filesystem.
    
    Args:
        dir_path: Relative path to directory. Use "." for root.
        
    Returns:
        List of files and directories with type indicators
    """
    try:
        full_path = MANAGED_DIR / dir_path
        full_path = full_path.resolve()
        
        if not str(full_path).startswith(str(MANAGED_DIR.resolve())):
            return ["Error: Access denied - path outside managed directory"]
        
        if not full_path.exists():
            return [f"Error: Directory '{dir_path}' not found"]
        
        if not full_path.is_dir():
            return [f"Error: '{dir_path}' is not a directory"]
        
        items = []
        for item in sorted(full_path.iterdir()):
            if item.is_dir():
                items.append(f"[DIR]  {item.name}/")
            else:
                size = item.stat().st_size
                items.append(f"[FILE] {item.name} ({size} bytes)")
        
        return items if items else ["Directory is empty"]
    
    except PermissionError:
        return [f"Error: Permission denied for '{dir_path}'"]
    except Exception as e:
        return [f"Error listing directory: {str(e)}"]


if __name__ == '__main__':
    try:
        print(f"Starting MCP server for directory: {MANAGED_DIR}")
        mcp.run(transport=cfg.MCP.TRANSPORT_TYPE)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
