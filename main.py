import os

ENTRY = (
    "$56.42 will be SOL's 24h low: $60 just gave way on a -1.9% "
    "slide from $59.85, and the first real bid sits at the $56 handle, not before."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
