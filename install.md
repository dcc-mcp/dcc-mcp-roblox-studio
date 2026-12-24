<!-- install-sop-version: 1 -->
# Install dcc-mcp-roblox-studio

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/dcc-buddy-roblox-studio-icon-dark.svg">
  <img align="right" src="docs/assets/dcc-buddy-roblox-studio-icon.svg" width="32" height="32" alt="">
</picture>

This adapter connects an MCP client to a running Roblox Studio session through the DCC Buddy bridge plugin.

## Requirements

- Roblox Studio with local plugin loading enabled.
- Python 3.9 or newer.
- A local MCP client that can launch stdio servers.

## Install the adapter

The DCC Buddy CLI is the standard installation and activation path. Install the
official `dccmcp` executable from the
[DCC Buddy CLI distribution](https://github.com/dcc-mcp/dcc-mcp-cli). Older
installations may provide `dcc-mcp-cli` as a compatibility alias; use the same
arguments with whichever name is available. Review the installer before running
it, then confirm the executable:

```powershell
Invoke-WebRequest https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.ps1 -OutFile .\install-cli.ps1
Get-Content -Raw .\install-cli.ps1
& .\install-cli.ps1
dccmcp --version
```

```sh
curl -fL https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.sh -o install-cli.sh
cat install-cli.sh
sh ./install-cli.sh
dccmcp --version
```

Use the CLI to build the adapter install plan, execute it, and verify the
connection:

```sh
dccmcp install --dcc-type roblox-studio --json
dccmcp install --dcc-type roblox-studio --execute
dccmcp list
```

If the published release catalog has not indexed the adapter yet, build and
execute the plan with `--catalog` pointing to a verified catalog that contains
`dcc-mcp-roblox-studio`.

For a Python-only environment that does not use the shared CLI, the wheel
remains a host-side supplement. It installs the standalone adapter but does not
register it in the CLI catalog:

```powershell
python -m pip install --upgrade dcc-mcp-roblox-studio
```

A standalone wheel installation requires `dcc-mcp-core>=0.22.2,<0.23.0`. The
lower bound is the current organization baseline and keeps Python 3.7
compatibility through 2026-12-31.

## Install the Roblox Studio plugin

1. Run `python plugin/build_plugin.py` from a source checkout, or use the packaged `RobloxStudioDccMcpPlugin.rbxmx` file.
2. Copy `RobloxStudioDccMcpPlugin.rbxmx` into the Roblox Studio local Plugins folder.
3. Restart Roblox Studio and enable the `DCC Buddy for Roblox Studio` plugin.
4. Enable HTTP requests in Roblox Studio when the plugin prompts for access.

The sidecar listens on `127.0.0.1:9001` by default. The Studio plugin connects
to that WebSocket endpoint; it does not listen on the port. The bundled plugin
uses port `9001`, so a different `--ws-port` also requires a plugin bundle
configured for the same endpoint.

## Start the stdio server

```powershell
dcc-mcp-roblox-studio --ws-port 9001
```

Configure the MCP client with the stdio command:

```json
{
  "mcpServers": {
    "dcc-mcp-roblox-studio": {
      "command": "dcc-mcp-roblox-studio",
      "args": ["--ws-port", "9001"]
    }
  }
}
```

Call `roblox_list_studios` first when multiple Studio sessions are running. Pass the returned `studio_id` to later tools.

## Verify the connection

Use the adapter's `roblox_list_studios` tool. A ready session reports its Studio identifier and bridge state. Follow with `roblox_get_studio_state` to verify the selected session.

## Troubleshooting

- Confirm the plugin is enabled in Roblox Studio.
- Confirm HTTP requests are enabled in Studio.
- Confirm the stdio server and Studio plugin use the same WebSocket port.
- Use `roblox_list_studios` to select the correct Studio instance when several sessions are open.

## Uninstall

```powershell
python -m pip uninstall dcc-mcp-roblox-studio
```

Remove the `DCC Buddy for Roblox Studio` plugin from the Roblox Studio local Plugins folder if it is no longer needed.
`dcc-mcp-core` may be shared with other adapters; remove it separately only if
it is no longer needed by any other installation.
