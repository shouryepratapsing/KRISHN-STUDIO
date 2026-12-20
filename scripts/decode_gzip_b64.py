import base64
import gzip
import sys
from pathlib import Path

source = Path(sys.argv[1])
destination = Path(sys.argv[2])
encoded = "".join(source.read_text(encoding="ascii").split())


def decompress(value):
    return gzip.decompress(base64.b64decode(value, validate=True))


try:
    decoded = decompress(encoded)
except Exception as original_error:
    decoded = None
    for index in range(len(encoded)):
        candidate = encoded[:index] + encoded[index + 1 :]
        try:
            decoded = decompress(candidate)
            print(f"Recovered one extra base64 character in {source}")
            break
        except Exception:
            continue
    if decoded is None:
        raise SystemExit(f"Could not decode {source}: {original_error}")

destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_bytes(decoded)
print(f"Decoded {source} -> {destination} ({len(decoded)} bytes)")
