# Check what other dossier files say about handler RVAs
import json, os, glob
for f in glob.glob(r"C:\Users\user\Downloads\eac\workflow_dossier\*.json"):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fh:
        data = fh.read()
    if '22E007' in data.upper() or '22e007' in data or 'ioctl' in data.lower() or 'IOCTL' in data:
        print(f"--- {os.path.basename(f)} has ioctl references ---")
