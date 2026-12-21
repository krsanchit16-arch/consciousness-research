#!/usr/bin/env python3
"""Download a data file into sources/data/. Stdlib only.

Agents have WebSearch and WebFetch for pages, but a dataset is bytes, not a page. This is the
only way they can put a file on disk from the internet: a GET, a size cap, and a fixed
destination, so every download is visible in one directory instead of scattered by whatever
flags someone passed to curl.

    python3 fetch.py <url> [filename]

Prints the path and the byte count. Refuses anything but http/https, and anything over the cap.
"""
import shutil, sys, urllib.parse, urllib.request
from pathlib import Path

DEST = Path(__file__).parent / "sources" / "data"
CAP = 400 * 1024 * 1024        # 400 MB: a long EEG recording, not a mirror of someone's archive
UA = "consciousness-research/1.0 (automated research agent)"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    url = sys.argv[1]
    u = urllib.parse.urlparse(url)
    if u.scheme not in ("http", "https"):
        sys.exit(f"only http/https, not {u.scheme!r}")
    name = sys.argv[2] if len(sys.argv) > 2 else Path(u.path).name or "download"
    name = Path(name).name                      # no directory traversal out of sources/data
    DEST.mkdir(parents=True, exist_ok=True)
    out = DEST / name
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        n = int(r.headers.get("Content-Length") or 0)
        if n > CAP:
            sys.exit(f"{n} bytes exceeds the {CAP} cap; pick a smaller file or a subset")
        with open(out, "wb") as f:
            copied = 0
            while chunk := r.read(1 << 20):
                copied += len(chunk)
                if copied > CAP:
                    f.close(); out.unlink()
                    sys.exit(f"exceeded the {CAP} byte cap mid-download; aborted")
                f.write(chunk)
    print(f"{out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
