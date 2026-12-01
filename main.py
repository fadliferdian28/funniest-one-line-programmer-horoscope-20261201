"""Funniest One-Line Programmer Horoscope — entry writer (stdlib only)."""
import os

SENTENCE = "Your stars predict a code review where every comment starts with 'nit:' — and none of them will be."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
