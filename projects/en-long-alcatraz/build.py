"""Build the long video (horizontal 1920x1080): python3 build.py [--only 3-7] [--no-animate]
See ../en-long-common/build_long.py."""
import os
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DIR, "..", "en-long-common"))
from build_long import main  # noqa: E402

if __name__ == "__main__":
    main(DIR)
