#!/usr/bin/env python3
"""Entry for make.fun bounty u-garap-jel-most-dramatic-one-line-resignation-e5935ab1 by @piratedyan-02. Writes fixed text to entry.txt."""
import os
TEXT = "I resign effective immediately — keep the mug, the meetings, and the version of me that answered 'per my last email' with a smile; she has left the building and taken the good stapler."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()
