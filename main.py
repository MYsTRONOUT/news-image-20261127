# main.py — entrypoint: ships the pre-rendered front page to /output/entry.png.
# The image is drawn by generate.py (same repo) from the 45 stories of 27 Nov 2026.
# No network, no randomness: the same bytes are written on every run.
import os
import shutil


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
