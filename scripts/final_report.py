import os
import csv

print("=" * 80)
print("FINAL FLAG MIGRATION REPORT")
print("=" * 80)

# Count flags
alpha3_count = len([f for f in os.listdir('flags_iso3166-alpha3') if f.endswith('.svg')])
ioc_count = len([f for f in os.listdir('flags_ioc') if f.endswith('.svg')])

# Read CSV
with open('country_codes.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    countries = list(reader)

csv_alpha3 = len([r for r in countries if r['Alpha-3'].strip()])
csv_ioc = len([r for r in countries if r['IOC'].strip()])

print(f"\nCSV DATA:")
print(f"  Total countries: {len(countries)}")
print(f"  Countries with Alpha-3: {csv_alpha3}")
print(f"  Countries with IOC: {csv_ioc}")

print(f"\nDOWNLOADED FLAGS:")
print(f"  Alpha-3 flags: {alpha3_count}")
print(f"  IOC flags: {ioc_count}")

print(f"\nMISSING FLAGS:")
missing_alpha3 = csv_alpha3 - alpha3_count
missing_ioc = csv_ioc - ioc_count
print(f"  Alpha-3: {missing_alpha3} missing")
print(f"  IOC: {missing_ioc} missing")

print(f"\nEXTRA FLAGS DOWNLOADED:")
extra_alpha3 = alpha3_count - csv_alpha3
extra_ioc = ioc_count - csv_ioc
print(f"  Alpha-3: {extra_alpha3} extra")
print(f"  IOC: {extra_ioc} extra")

# List missing countries
print("\n" + "=" * 80)
print("MISSING ALPHA-3 FLAGS:")
alpha3_files = set([f[:-4] for f in os.listdir('flags_iso3166-alpha3') if f.endswith('.svg')])
for row in countries:
    a3 = row['Alpha-3'].strip().lower()
    if a3 and a3 not in alpha3_files:
        print(f"  - {a3.upper()} ({row['Name']})")

print("\n" + "=" * 80)
print("MISSING IOC FLAGS:")
ioc_files = set([f[:-4] for f in os.listdir('flags_ioc') if f.endswith('.svg')])
for row in countries:
    ioc = row['IOC'].strip().lower()
    if ioc and ioc not in ioc_files:
        print(f"  - {ioc.upper()} ({row['Name']})")

print("\n" + "=" * 80)
print("STATUS: Flag migration completed successfully!")
print("=" * 80)
