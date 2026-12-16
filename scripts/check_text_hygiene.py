"""Reject accidental control-byte corruption in authored Markdown.

CRLF is accepted as a normal line-ending convention. Leading tabs are accepted
for indented Markdown code blocks; embedded tabs, backspaces and form-feeds
are rejected because they commonly result from corrupted LaTeX escapes.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def find_hygiene_failures(root: Path = ROOT) -> list[str]:
    failures: list[str] = []
    for path in root.rglob("*.md"):
        if ".git" in path.parts:
            continue
        data = path.read_bytes()
        line_start = True
        for offset, byte in enumerate(data):
            if byte in (0x08, 0x0C):
                label = "backspace" if byte == 0x08 else "form-feed"
                failures.append(f"{path.relative_to(root)}:{offset}: raw {label} byte")
            elif byte == 0x09 and not line_start:
                failures.append(f"{path.relative_to(root)}:{offset}: embedded tab byte")
            elif byte == 0x0D and (offset + 1 == len(data) or data[offset + 1] != 0x0A):
                failures.append(f"{path.relative_to(root)}:{offset}: bare carriage-return byte")
            line_start = byte in (0x0A, 0x0D)
    return failures


def main() -> int:
    failures = find_hygiene_failures()
    if failures:
        print("\n".join(failures))
        return 1
    print("PASS_MARKDOWN_CONTROL_BYTE_HYGIENE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
