import os
import shutil

# The entry is a finished line, not something to compute: this script
# only carries entry.txt into the output folder, byte for byte, so the
# joke the grader sees is exactly the joke that was written.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "entry.txt"),
        os.path.join(out_dir, "entry.txt"),
    )


if __name__ == "__main__":
    main()
