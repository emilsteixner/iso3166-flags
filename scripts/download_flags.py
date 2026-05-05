import os
import requests
import csv

dirs_to_empty = [
    'flags_iso3166-alpha3',
    'flags_ioc',
]

print("Emptying directories...")
for dir_path in dirs_to_empty:
    full_path = os.path.join(os.getcwd(), dir_path)
    if os.path.exists(full_path):
        for file in os.listdir(full_path):
            file_path = os.path.join(full_path, file)
            if os.path.isfile(file_path):
                os.remove(file_path)
        print(f"  Emptied: {dir_path}")

print("\nReading country codes...")
alpha3_codes = []
ioc_codes = []

with open('country_codes.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        alpha2 = row['ISO3166 Alpha-2'].strip().lower()
        alpha3 = row['Alpha-3'].strip().lower()
        ioc = row['IOC'].strip().lower()
        
        if alpha3:
            alpha3_codes.append((alpha3, alpha2, row['Name']))
        if ioc:
            ioc_codes.append((ioc, alpha2, row['Name']))

print(f"  Found {len(alpha3_codes)} Alpha-3 codes")
print(f"  Found {len(ioc_codes)} IOC codes")

base_url = "https://raw.githubusercontent.com/catamphetamine/country-flag-icons/master/flags/3x2"

os.makedirs('flags_iso3166-alpha3', exist_ok=True)
os.makedirs('flags_ioc', exist_ok=True)

print("\nDownloading Alpha-3 flags...")
alpha3_success = 0
alpha3_failed = []

for alpha3, alpha2, name in alpha3_codes:
    flag_url = f"{base_url}/{alpha2.upper()}.svg"
    try:
        response = requests.get(flag_url, timeout=5)
        if response.status_code == 200:
            output_path = f'flags_iso3166-alpha3/{alpha3}.svg'
            with open(output_path, 'wb') as f:
                f.write(response.content)
            alpha3_success += 1
            if alpha3_success % 50 == 0:
                print(f"  Downloaded {alpha3_success} flags...")
        else:
            alpha3_failed.append((alpha3, alpha2, name))
    except Exception as e:
        alpha3_failed.append((alpha3, alpha2, name))

print(f"\nDownloading IOC flags...")
ioc_success = 0
ioc_failed = []

for ioc, alpha2, name in ioc_codes:
    flag_url = f"{base_url}/{alpha2.upper()}.svg"
    try:
        response = requests.get(flag_url, timeout=5)
        if response.status_code == 200:
            output_path = f'flags_ioc/{ioc}.svg'
            with open(output_path, 'wb') as f:
                f.write(response.content)
            ioc_success += 1
            if ioc_success % 50 == 0:
                print(f"  Downloaded {ioc_success} flags...")
        else:
            ioc_failed.append((ioc, alpha2, name))
    except Exception as e:
        ioc_failed.append((ioc, alpha2, name))

print(f"\n=== SUMMARY ===")
print(f"Alpha-3: {alpha3_success} downloaded, {len(alpha3_failed)} failed")
print(f"IOC: {ioc_success} downloaded, {len(ioc_failed)} failed")

if alpha3_failed:
    print(f"\nFailed Alpha-3: {len(alpha3_failed)}")
    for code, alpha2, name in alpha3_failed[:10]:
        print(f"  - {code} ({name})")

if ioc_failed:
    print(f"\nFailed IOC: {len(ioc_failed)}")
    for code, alpha2, name in ioc_failed[:10]:
        print(f"  - {code} ({name})")
