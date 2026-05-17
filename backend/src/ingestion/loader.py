# loader.py
# Kaam: kisi bhi directory se files padhna

from pathlib import Path

DEFAULT_PROJECT_DIR = (
    "C:/Users/krushna sonawane/OneDrive/Desktop/AI_Hack/ai-news-aggregator"
)


def load_files(directory: str | None = None) -> list[dict]:
    files = []
    target_dir = directory or DEFAULT_PROJECT_DIR
    root = Path(target_dir)

    if not root.exists():
        print(f"Directory not found: {root}")
        return files

    for pattern in ("*.py", "*.md", "*.yml"):
        for file_path in root.rglob(pattern):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                files.append(
                    {
                        "path": str(file_path),
                        "content": content,
                        "line_count": len(
                            [line for line in content.splitlines() if line.strip()]
                        ),
                    }
                )
            except Exception as e:
                print(f"skip file: {file_path} - {e}")

    return files


if __name__ == "__main__":
    import sys

    directory = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PROJECT_DIR
    result = load_files(directory)

    print(f"\nTotal files: {len(result)}")
    for f in result:
        print(f"  {f['path']} - {f['line_count']} lines")
