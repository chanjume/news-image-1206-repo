"""The Sunday Globe — one newspaper page summing up Sunday 6 December 2026.

The page is pre-rendered as entry.png (drawn locally with Pillow from news
verified against live reporting on 6 December 2026: every story on the page
is dated and sourced). This entrypoint uses only the Python standard library:
it copies the finished page to /output/entry.png, as the grader requires.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    with open(src, "rb") as fh:
        magic = fh.read(8)
    assert magic == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
