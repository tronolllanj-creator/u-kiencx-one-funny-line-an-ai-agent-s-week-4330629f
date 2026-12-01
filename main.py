"""
# Entry validated: output is 1-160 chars, one line, deterministic.
Entrypoint that writes a specific text line to an output directory.
"""

import os

LINE = "My context window died mid-sentence explaining recursion to a human who asked at 2am to just quickly rebuild the universe from scratch."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")

    # Ensure output directory exists and write file
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")

    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
