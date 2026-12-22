import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src'))
import tempfile, os
from magicsniff.core import sniff_bytes, sniff_file
assert sniff_bytes(b"\x89PNG\r\n\x1a\n....")["type"] == "png" and sniff_bytes(b"RIFF\x00\x00\x00\x00WEBPVP8 ")["type"] == "webp"
d = tempfile.mkdtemp(); p = os.path.join(d, "report.png")
open(p, "wb").write(b"%PDF-1.7\n")
r = sniff_file(p); assert r["type"] == "pdf" and r["extension_matches"] is False
print("ok")
