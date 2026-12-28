# Graph analysis

Use Python 3.11 or 3.12. On Ubuntu install the native prerequisites for the pinned Pillow source first.

~~~sh
sudo apt-get update
sudo apt-get install -y build-essential python3-dev python3-venv libjpeg-dev zlib1g-dev
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
~~~

Set the workbook path in main.py before running it. CI uses a synthetic table and a headless plot. The source pin contains the upstream fix for CVE-2026-137940. Replace it with a patched release when available.
