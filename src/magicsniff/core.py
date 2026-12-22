"""Pure functions behind the magicsniff tools (no MCP dependency, easy to test)."""
import os

SIGS = [(b"\x89PNG\r\n\x1a\n", 0, "png", "image/png"), (b"%PDF-", 0, "pdf", "application/pdf"),
        (b"PK\x03\x04", 0, "zip", "application/zip"), (b"\x1f\x8b", 0, "gzip", "application/gzip"),
        (b"\x7fELF", 0, "elf", "application/x-executable"), (b"GIF87a", 0, "gif", "image/gif"),
        (b"GIF89a", 0, "gif", "image/gif"), (b"\xff\xd8\xff", 0, "jpeg", "image/jpeg"),
        (b"WEBP", 8, "webp", "image/webp"), (b"ftyp", 4, "mp4", "video/mp4"), (b"SQLite format 3\x00", 0, "sqlite", "application/vnd.sqlite3"),
        (b"7z\xbc\xaf\x27\x1c", 0, "7z", "application/x-7z-compressed"), (b"\x00asm", 0, "wasm", "application/wasm")]

def sniff_bytes(head: bytes) -> dict:
    """Detect a format from the first bytes of a file."""
    for sig, off, name, mime in SIGS:
        if head[off:off + len(sig)] == sig:
            return {"type": name, "mime": mime}
    try:
        head.decode("utf-8"); return {"type": "text", "mime": "text/plain"}
    except UnicodeDecodeError:
        return {"type": "unknown", "mime": "application/octet-stream"}

def sniff_file(path: str) -> dict:
    """Detect the format of a local file from its first 32 bytes, and say if the extension disagrees."""
    p = os.path.expanduser(path)
    with open(p, "rb") as f: r = sniff_bytes(f.read(32))
    ext = os.path.splitext(p)[1].lstrip(".").lower()
    r["extension_matches"] = ext in (r["type"], {"jpeg": "jpg", "text": "txt"}.get(r["type"], r["type"]))
    return r
