# Custom Local File System MCP

A local [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server built with [FastMCP](https://gofastmcp.com/). It exposes basic file operations to compatible AI clients over **stdio**.

## Tools

| Tool | What it does |
| --- | --- |
| `read_file(file_path)` | Reads a text file |
| `write_file(file_path, content)` | Creates or overwrites a text file |
| `list_files(directory_path)` | Lists entries in a directory |
| `move_file(source_path, destination_path)` | Moves or renames a file |
| `delete_file(file_path)` | Deletes a file |

## Requirements

- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended)
- Claude Desktop or ChatGPT Desktop, depending on the setup below

## Install and run locally

Open PowerShell or a terminal in this project directory:

```powershell
uv sync
uv run main.py
```

The server uses stdio, so it is normally launched by the client rather than kept running in a separate terminal. To stop a manual run, press Ctrl+C.

Project directory on the machine this README was created on:

```text
C:\Users\ASUS\Desktop\Custom Local File System MCP
```

Replace that path in client configuration if the project is stored elsewhere. Keep the path absolute.

## Claude Desktop setup (Windows)

1. Install or update [Claude Desktop](https://claude.com/download).
2. In Claude Desktop, open **Settings > Developer > Edit Config**. This opens `%APPDATA%\Claude\claude_desktop_config.json`.
3. Add the server entry below to the existing JSON. Preserve any other entries already in `mcpServers`.

```json
{
  "mcpServers": {
    "custom-local-file-system": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "C:\\Users\\ASUS\\Desktop\\Custom Local File System MCP",
        "main.py"
      ]
    }
  }
}
```

4. Save the file and fully quit and reopen Claude Desktop.
5. Open a chat and check the MCP/tools indicator for the server. Try asking Claude to list a directory or read a file you choose.

If Claude cannot find `uv`, use the full path to `uv.exe` as the `command` value. You can find it in PowerShell with `Get-Command uv`. Check Claude's MCP logs under `%APPDATA%\Claude\logs` if the server does not start.

## ChatGPT setup

### ChatGPT Desktop (local MCP)

ChatGPT Desktop can use local MCP apps included in a plugin. Local plugin tools are available in the desktop app; saving a plugin to your account does not make a local server available in ChatGPT on the web or mobile.

1. Install or update ChatGPT Desktop and open **Plugins**.
2. Install/open **Plugin Creator** and start a chat with it.
3. Ask it to create a plugin that includes a **local MCP app** launched with this command:
   - Command: `uv`
   - Arguments: `run`, `--directory`, `C:\Users\ASUS\Desktop\Custom Local File System MCP`, `main.py`
4. Review the generated app/plugin configuration and its requested tools, then save/install the plugin.
5. Start a new chat, mention the plugin with `@`, and test a read or directory-list operation.

If the Plugin Creator UI does not offer local MCP apps, check that ChatGPT Desktop is up to date and that plugin creation is available for your account/workspace. Do not paste the Claude JSON into ChatGPT; the clients use different setup flows.

### ChatGPT web (remote MCP)

ChatGPT web does **not** connect directly to a local stdio server. It requires a remote HTTPS MCP endpoint, or an available Secure MCP Tunnel. This project currently uses stdio and does not provide an HTTP endpoint, so it cannot be added to ChatGPT web as-is. To use it on the web, first add a supported remote transport/tunnel setup, then in ChatGPT go to **Plugins > + > Add custom MCP server**, enter the endpoint or tunnel, review the tools, and create the plugin. Access depends on your plan and workspace permissions. See [OpenAI's custom MCP server guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt).

## Security and data access

This server currently accepts arbitrary paths and does not restrict operations to a project folder or allowlist. Its tools can read, overwrite, move, or delete files that the operating system account can access. Connect it only to clients you trust, and be precise about paths and destructive requests. Consider adding a directory allowlist and confirmation safeguards before using it with sensitive files.

## Troubleshooting

- **Server does not start:** run `uv sync`, then `uv run main.py` in a terminal and inspect any error.
- **Client cannot find `uv`:** set `command` to the full path returned by `Get-Command uv`.
- **Tools do not appear:** check the JSON syntax, confirm the project path, then fully restart the client.
- **ChatGPT web cannot connect:** the current implementation is stdio-only; use ChatGPT Desktop's local MCP plugin flow or add a supported remote transport/tunnel.

## References

- [MCP: connect local servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers)
- [FastMCP documentation](https://gofastmcp.com/)
- [ChatGPT plugins and local MCP apps](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
- [Connect custom MCP servers in ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
