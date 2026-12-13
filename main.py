import os

ENTRY = (
    "Sayur asem: bruise the melinjo leaves, never chop them, and add "
    "tamarind off the heat so the sour stays bright—Mom tasted once, "
    "said 'kurang berani,' and the whole steaming pot stood up straighter."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((ENTRY + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
