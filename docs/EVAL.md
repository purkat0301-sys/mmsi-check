# How mmsi-check was checked

The MID set in `src/mmsi_check/mids.py` is a snapshot of the three-digit codes on the official ITU [Table of Maritime Identification Digits](https://www.itu.int/en/ITU-R/terrestrial/fmd/Pages/mid.aspx), retrieved 2026-12-01 (292 allocated codes). Administration names are not stored.

- Unit tests require a documented kind and a known MID for a ship (`232123456`, United Kingdom MID 232), a group, a coast station, a 111 SAR aircraft identity, a 97 AIS SAR identity, an associated craft, an aid to navigation and a handheld identity, and they require `200123456` to fail as `unknown-mid` and `123456789` as `bad-format`.
- Example CSVs are checked in CI.

A passing check means the number is well formed and the MID is in the snapshot, not that an administration has assigned it to this station. The snapshot is not a live ITU feed.
