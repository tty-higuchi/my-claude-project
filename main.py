import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")


def count_file(filepath: Path) -> tuple[int, int]:
    """ファイルの行数と単語数を返す。"""
    text = filepath.read_text(encoding="utf-8")
    lines = text.splitlines()
    words = text.split()
    return len(lines), len(words)


def main():
    target_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    txt_files = sorted(target_dir.glob("*.txt"))

    if not txt_files:
        print("テキストファイル (.txt) が見つかりませんでした。")
        return

    total_lines = 0
    total_words = 0

    print(f"{'ファイル名':<30} {'行数':>8} {'単語数':>8}")
    print("-" * 48)

    for f in txt_files:
        lines, words = count_file(f)
        total_lines += lines
        total_words += words
        print(f"{f.name:<30} {lines:>8} {words:>8}")

    print("-" * 48)
    print(f"{'合計':<30} {total_lines:>8} {total_words:>8}")


if __name__ == "__main__":
    main()
