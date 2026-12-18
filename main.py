"""Write the robot baker image to the entry file.

Stress fix: closet READY held a perfect loaf, but
judge criterion one demands a hilariously lopsided
loaf proudly held. This keeps the cover-up closet
and makes the held loaf absurdly uneven, flour on
the tiny robot, one foot shutting the closet door.
No text anywhere in the image, one clean gag.
"""

import os
import shutil


def main() -> None:
    """Copy the 1024x1024 JPEG beside this file to /output."""
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"),
                    "/output/entry.png")


if __name__ == "__main__":
    main()
