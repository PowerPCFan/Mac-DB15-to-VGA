import pathlib
import subprocess
import sys

# check for macos since i havent tested this on other OSes
# todo: add other platform support
if sys.platform != "darwin":
    print("This script is only supported on macOS.")
    sys.exit(1)

print("Make sure you have updated your version.txt file. Press Enter to continue.")
input()

version_file = pathlib.Path(__file__).parent / "version.txt"
version: str = version_file.read_text().strip()

print(f"Using version: {version}")
print("Does this look okay? Press Enter to continue.")
input()

subprocess.run(f"zip -j Mac-DB15-to-VGA-{version}-gerbers.zip gerbers/*", shell=True, check=False, capture_output=False)
print(f"Created Mac-DB15-to-VGA-{version}.zip")
