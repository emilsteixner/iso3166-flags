# ISO 3166 Country Flags

A clean, comprehensive dataset of country flags in SVG format, available as 3x2 (3:2 aspect ratio) flags.

Forked from [amckenna41/iso3166-flags](https://github.com/amckenna41/iso3166-flags), maintained by [emilsteixner](https://github.com/emilsteixner).

## Flag Collections

| Directory | Code Standard | Description |
|-----------|---------------|-------------|
| `flags_ioc/` | IOC | International Olympic Committee codes (206 flags) |
| `flags_iso3166-alpha3/` | ISO 3166-1 Alpha-3 | Three-letter country codes (249 flags) |

All flags use the **3x2 (3:2) aspect ratio** as standardized by the International Olympic Committee.

## Quick Stats

- **206** IOC flags in `flags_ioc/`
- **249** ISO 3166-1 Alpha-3 flags in `flags_iso3166-alpha3/`
- All flags in SVG format
- All flags 3x2 aspect ratio

## Installation

Clone the repository:

```bash
git clone https://github.com/emilsteixner/iso3166-flags.git
```

Or download the latest release from the [Releases](https://github.com/emilsteixner/iso3166-flags/releases) page.

## Usage

Flags are referenced by their filename (without `.svg` extension):

**IOC flags** - use the three-letter IOC code:
```html
<img src="flags_ioc/usa.svg" alt="United States">
<img src="flags_ioc/ger.svg" alt="Germany">
```

**ISO 3166-1 Alpha-3 flags** - use the three-letter ISO code:
```html
<img src="flags_iso3166-alpha3/usa.svg" alt="United States">
<img src="flags_iso3166-alpha3/deu.svg" alt="Germany">
```

## Flag Sources

Flags are sourced from:
- [catamphetamine/country-flag-icons - 3x2 flags](https://github.com/catamphetamine/country-flag-icons/tree/master/flags/3x2)
- [Wikimedia Commons](https://commons.wikimedia.org/)

## Scripts

The `scripts/` directory contains Python scripts for maintaining the dataset:

- `download_flags.py` - Download flags from source
- `parse_codes.py` - Generate country codes CSV from Wikipedia data
- `check_ioc.py` - Verify IOC flag coverage
- `verify_sample.py` - Sample verification of flag files
- `final_report.py` - Generate migration report

These scripts require the `country_codes.csv` file and are intended for maintainers.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

For flag corrections or additions, please open an issue with:
- Country name and code
- Source URL for the flag
- Reason for the change

## License

[MIT License](LICENSE)

## References

- [ISO 3166-1 on Wikipedia (German)](https://de.wikipedia.org/wiki/ISO-3166-1-Kodierliste)
- [catamphetamine/country-flag-icons - 3x2 flags](https://github.com/catamphetamine/country-flag-icons/tree/master/flags/3x2)
- [Original repo: amckenna41/iso3166-flags](https://github.com/amckenna41/iso3166-flags)

## Contact

- Issues: [GitHub Issues](https://github.com/emilsteixner/iso3166-flags/issues)
- Repository: [emilsteixner/iso3166-flags](https://github.com/emilsteixner/iso3166-flags)

---

[Back to top](#iso-3166-country-flags)
