# Custom Local File System MCP

A local [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server built with [FastMCP](https://gofastmcp.com/). It exposes basic file operations to compatible AI clients over **stdio**.

## Deployed MCP endpoint

The server is also deployed at:

```text
https://file-system.fastmcp.app/mcp
```

Use this URL when configuring a client that supports remote MCP over Streamable HTTP. The hosted deployment runs remotely and does not directly access files on your personal computer. Use the local stdio setup below when you want the server process to run on your own machine.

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
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended) for local setup
- Claude Desktop or ChatGPT Desktop for local stdio setup; ChatGPT web with an eligible account/workspace for the hosted endpoint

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

## Claude Desktop setup (Windows, local server)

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

### ChatGPT web (hosted remote MCP)

ChatGPT web connects to remote MCP endpoints. To add this deployment:

1. In ChatGPT, open **Plugins**, select **+**, then **Add custom MCP server**.
2. Enter a name such as `Custom Local File System`.
3. For the server endpoint, enter `https://file-system.fastmcp.app/mcp`.
4. Configure authentication if prompted, review the discovered tools, then create the plugin.
5. Start a chat, select or @mention the plugin, and try a directory-list or read operation.

Availability and workspace permissions depend on your ChatGPT plan and settings. For details, see [OpenAI's custom MCP server guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt).

## Security and data access

This server accepts arbitrary paths and does not restrict operations to a project folder or allowlist. Its tools can read, overwrite, move, or delete files accessible to the server process. The hosted deployment operates on the deployment environment's filesystem; it does not directly access your computer's files. Connect only to clients and deployments you trust, and be precise about paths and destructive requests. Consider adding a directory allowlist and confirmation safeguards before using it with sensitive files.

## Troubleshooting

- **Local server does not start:** run `uv sync`, then `uv run main.py` in a terminal and inspect any error.
- **Client cannot find `uv`:** set `command` to the full path returned by `Get-Command uv`.
- **Local tools do not appear:** check the JSON syntax, confirm the project path, then fully restart the client.
- **ChatGPT web cannot connect:** check that you entered the deployed HTTPS endpoint and that your account/workspace allows custom MCP servers.

## References

- [MCP: connect local servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers)
- [FastMCP documentation](https://gofastmcp.com/)
- [ChatGPT plugins and local MCP apps](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
- [Connect custom MCP servers in ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
