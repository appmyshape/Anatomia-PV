import base64, pathlib
for b64 in pathlib.Path(".").rglob("*.b64"):
    target = b64.with_suffix("")
    target.write_bytes(base64.b64decode(b64.read_text()))
    print("decoded", target)
