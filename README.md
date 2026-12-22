# magicsniff

File type detector MCP server: identifies files by magic bytes (PNG, PDF, ZIP, gzip, ELF, WebP and more), not by extension.

Experimental Model Context Protocol server that reads the first bytes of a local file and names its real format, which catches renamed or mislabeled uploads.

Status: experimental, a small learning project. Tool names and outputs may change.

## Tools

- `sniff_file`: Detect the format of a local file from its first 32 bytes, and say if the extension disagrees.
- `sniff_bytes`: Detect a format from the first bytes of a file.

## Run

```
uvx --from git+https://github.com/tahuq/magicsniff magicsniff
```

Client config (Claude Desktop, Cursor, or any MCP client that launches stdio servers):

```json
{"mcpServers": {"magicsniff": {"command": "uvx", "args": ["--from", "git+https://github.com/tahuq/magicsniff", "magicsniff"]}}}
```

## Develop

```
python tests/test_core.py
```

The core functions have no MCP dependency, so the tests run with the standard library only.

## License

MIT
