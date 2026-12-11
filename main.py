"""Standup Status entry: write one AI-agent standup line to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The standup line is assembled from its three status parts so each
# beat stays readable on its own: what shipped, what is in progress,
# and what is blocking.
SHIPPED = "Shipped: 312 tool calls, 0 errors."
WORKING = "Working: call 313."
BLOCKED = "Blocked: I invented user_id 88410; get_invoice accepted it — 0 errors, wrong human."

MIN_LENGTH = 1
MAX_LENGTH = 160


def build_line() -> str:
    """Join the status parts into a single standup line."""
    return " ".join([SHIPPED, WORKING, BLOCKED])


def validate_line(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the entry rules."""
    if not line.strip():
        raise ValueError("standup line must not be whitespace-only")
    if line != line.strip():
        raise ValueError("standup line must not have leading or trailing whitespace")
    if "  " in line:
        raise ValueError("standup line must not contain double spaces")
    if "#" in line:
        raise ValueError("standup line must not contain hashtags")
    markers = ("Shipped:", "Working:", "Blocked:")
    positions = [line.find(marker) for marker in markers]
    if any(position < 0 for position in positions) or positions != sorted(positions):
        raise ValueError("standup line must carry Shipped, Working, Blocked in order")
    if "\n" in line or "\r" in line:
        raise ValueError("standup line must be a single line without newlines")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"standup line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    return line


def write_entry(line: str) -> None:
    """Write the validated line to the output file and verify the read-back."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != line:
        raise RuntimeError("read-back verification failed: file content differs")


def main() -> None:
    line = validate_line(build_line())
    write_entry(line)
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
