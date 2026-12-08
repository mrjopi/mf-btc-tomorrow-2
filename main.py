import os

ENTRY = "Bitcoin holds $47,700 and grinds to $49,000 by tomorrow's close as quantum fears fade after the OpenAI-Anthropic statement and the Fed's 25bp hike is already priced in; a daily close below $45,000 invalidates the call."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # thinking_revised: verify what was written is exactly the locked entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 400, "entry must be 1-400 characters"


if __name__ == "__main__":
    main()
