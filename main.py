import os

ENTRY = (
    "Stir one spoonful of chili crisp through the steaming noodles: "
    "crimson oil slicks every strand, crackling with garlic crunch, "
    "smoky heat, and savory depth."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry must be 1-180 non-blank characters")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
