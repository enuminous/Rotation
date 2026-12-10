"""Reject accidental control-byte corruption in authored Markdown."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BAD = {0x08: "backspace", 0x0C: "form-feed", 0x0D: "carriage-return", 0x09: "tab"}


def main() -> int:
    failures = []
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        data = path.read_bytes()
        for offset, byte in enumerate(data):
            if byte in BAD:
                failures.append(f"{path.relative_to(ROOT)}:{offset}: raw {BAD[byte]} byte")
    if failures:
        print("\n".join(failures))
        return 1
    print("PASS_MARKDOWN_CONTROL_BYTE_HYGIENE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
