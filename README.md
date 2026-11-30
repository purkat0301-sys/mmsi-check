> **Need to check a column of MMSI numbers on a vessel or AIS file before you send it on? Start here.**
> mmsi-check confirms that an MMSI is nine digits, that it matches a documented station kind in ITU-R M.585, and that the maritime identification digits are in the official ITU table. It does not look the number up in a station registry.

<div align="center">

# mmsi-check

**Is this MMSI well formed, and is the MID allocated?**

[![CI](https://github.com/purkat0301-sys/mmsi-check/actions/workflows/ci.yml/badge.svg)](https://github.com/purkat0301-sys/mmsi-check/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Dependencies: 0](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

<img src="docs/csv.svg" alt="mmsi-check csv reporting an unknown MID, a number that is too short and a pattern that is not a documented MMSI form" width="800">

<sub>Real output on the fictional file in <a href="examples">examples/</a>. Made with <a href="https://github.com/purkat0301-sys/readme-shots">readme-shots</a>.</sub>

</div>

---

## Why

An MMSI is nine digits, but the first digits have a meaning (ship, coast station, SAR aircraft, and others) and three of them are a maritime identification digit allocated by the ITU. A typo that lands on an unallocated MID, or a nine-digit number that does not match a documented pattern, should be caught locally. A passing number is **not** proof that an administration issued it to this station.

## Quick start

```bash
pip install git+https://github.com/purkat0301-sys/mmsi-check

mmsi-check code 232123456
mmsi-check csv vessels.csv
```

Spaces and hyphens are ignored. The CSV command looks for columns named `mmsi`, `station` or `ais`. Override with `--col`.

## What it checks

| Reason | Meaning |
|---|---|
| `bad-length` | Not exactly nine digits after spaces and hyphens are removed |
| `bad-format` | A non-digit remains, or the number does not match a documented kind |
| `unknown-mid` | The three maritime identification digits are not in the ITU table snapshot (dated 2026-12-01, 292 codes) |

Kinds recognised (ITU-R M.585, and 97… for AIS SAR identities in common use):

| Kind | Pattern |
|---|---|
| `ship` | `MIDXXXXXX` (first digit 2-7) |
| `group` | `0MIDXXXXX` |
| `coast` | `00MIDXXXX` |
| `sar-aircraft` | `111MIDXXX` |
| `sar-ais` | `97MIDXXXX` |
| `associated` | `98MIDXXXX` (craft associated with a parent ship) |
| `aton` | `99MIDXXXX` (AIS aid to navigation) |
| `handheld` | `8MIDXXXXX` |

Exit codes: `0` all ok, `1` one or more bad numbers, `2` usage or read error.

## Use it in CI

```yaml
- run: pip install git+https://github.com/purkat0301-sys/mmsi-check
- run: mmsi-check csv vessels.csv
```

## Limitations

- A correct MID is not proof that the number was assigned, is still in use, or belongs to this ship.
- The MID list is a dated snapshot of the official ITU table, not a live feed. Administration names are not stored.
- Further device identities in later M.585 revisions are not classified in 0.1.0 and will be reported as `bad-format`.
- Tested on made-up tables and the public format rules, not on a live AIS extract.

## Compared with other options

A GitHub search on 2026-12-01 found no dedicated MMSI CSV checker. Vessel registries validate assignment; mmsi-check is a local format and MID check and sends nothing.

Related: [unlocode-check](https://github.com/purkat0301-sys/unlocode-check), [vgm-check](https://github.com/purkat0301-sys/vgm-check), [awb-check](https://github.com/purkat0301-sys/awb-check).

## Develop

```bash
python -m pip install -r requirements-dev.txt -e .
python -m pytest
```

Dependencies are pinned in `requirements-dev.txt`, and the workflow actions are pinned to commit SHAs. Plan: [ROADMAP.md](ROADMAP.md). Changes: [CHANGELOG.md](CHANGELOG.md). How it was checked: [docs/EVAL.md](docs/EVAL.md).

## License

MIT, see [LICENSE](LICENSE).
