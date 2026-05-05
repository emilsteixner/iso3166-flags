import csv
import os

# Get all IOC codes from CSV
ioc_codes = []
with open('country_codes.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        ioc = row['IOC'].strip()
        if ioc:  # Only non-empty IOC codes
            ioc_codes.append((row['Name'], ioc))

# Get all SVG files in IOC folder
ioc_dir = r'flags_ioc'
ioc_files = set()
for file in os.listdir(ioc_dir):
    if file.endswith('.svg'):
        ioc_files.add(file[:-4].lower())  # Remove .svg and convert to lowercase

# Check each IOC code
print("Checking IOC codes against flag files:\n")
missing = []
for name, ioc_code in ioc_codes:
    ioc_lower = ioc_code.lower()
    svg_file = f"{ioc_lower}.svg"
    
    if ioc_lower not in ioc_files:
        missing.append((name, ioc_code))
        print(f"[MISSING] {ioc_code} ({name}) - no {svg_file} found")
    else:
        print(f"[OK] {ioc_code} ({name})")

if missing:
    print(f"\n\n=== SUMMARY ===")
    print(f"Missing IOC flag files: {len(missing)}")
    for name, code in missing:
        print(f"  - {code} ({name})")
else:
    print(f"\n\n=== SUMMARY ===")
    print("All IOC codes have corresponding flag files!")
