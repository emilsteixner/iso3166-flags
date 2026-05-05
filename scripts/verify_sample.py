import csv
import os

# Read CSV
countries = []
with open('country_codes.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        countries.append(row)

# Sample indices for verification
sample_indices = [0, 10, 25, 50, 75, 100, 150, 200, 240, 250]

print("VERIFICATION SAMPLE - Country Codes vs Flag Files")
print("=" * 80)

alpha3_dir = 'flags_iso3166-alpha3'
ioc_dir = 'flags_ioc'

alpha3_files = set()
for f in os.listdir(alpha3_dir):
    if f.endswith('.svg'):
        alpha3_files.add(f[:-4])

ioc_files = set()
for f in os.listdir(ioc_dir):
    if f.endswith('.svg'):
        ioc_files.add(f[:-4])

for i in sample_indices:
    if i < len(countries):
        row = countries[i]
        name = row['Name']
        alpha2 = row['ISO3166 Alpha-2'].strip().lower()
        alpha3 = row['Alpha-3'].strip().lower()
        ioc = row['IOC'].strip().lower()
        
        alpha3_exists = alpha3 in alpha3_files if alpha3 else False
        ioc_exists = ioc in ioc_files if ioc else False
        
        print(f"\n{i}. {name}")
        print(f"   Alpha-2: {alpha2.upper()} | Alpha-3: {alpha3.upper()} | IOC: {ioc.upper() if ioc else 'N/A'}")
        print(f"   Alpha-3 flag: {'[OK]' if alpha3_exists else '[MISSING]'} {alpha3}.svg")
        if ioc:
            print(f"   IOC flag: {'[OK]' if ioc_exists else '[MISSING]'} {ioc}.svg")

print("\n" + "=" * 80)
print(f"Total countries: {len(countries)}")
print(f"Alpha-3 flags: {len(alpha3_files)}")
print(f"IOC flags: {len(ioc_files)}")
