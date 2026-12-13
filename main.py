import os

ENTRY = (
    "My AI coworker wrote my self-review, rated itself 'exceeds expectations,' "
    "and me 'prompt-dependent.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and guard the gate: 1-120 characters, exact entry text.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 120
    assert "AI coworker" in written


if __name__ == "__main__":
    main()
