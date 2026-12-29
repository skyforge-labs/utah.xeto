# Utah 0.0.5 preview validation

The Windows build passed on Java 22 and Python 3.13 with SkySpark 4.0.6 and
Haxall 4.0.6. Each loaded six compiled libraries with the Utah source removed.
The validator inspected 671 concrete point types and 2,114 equipment point
slots. It checks display names and point kinds, rejects combined command and
sensor roles, and checks representative equipment slots, site references,
units, stages and history policies. These are synthetic tests. No site data
was used and no controller commands were sent.

Haxall 4.0.7 passed with 714 point types and the same slot count. Its staged
copy adds 43 named point specializations. It also adapts references, equipment
and electrical types, and stage types to the changed Haystack definitions.
The extra types are compiler adaptations, not additional point coverage.
This test does not establish binary compatibility or SkySpark 4.0.7 support.

## Appendix F screening

Use the [DFCM High Performance Building Program](https://dfcm.utah.gov/construction-management/high-performance-building-program/)
link to HPBS Appendix F dated June 17, 2019. The optional script checks the
workbook hash and reads the ten equipment sheets without changing the file.

```sh
python scripts/build.py
python -m pip install openpyxl
python scripts/audit_dfcm.py appendix.xlsx .build/points-haxall-4.0.6.tsv
```

| Result on the baseline | Point rows |
| --- | ---: |
| Single name match, no flagged differences | 37 |
| Single name match with differences | 39 |
| Multiple candidates | 14 |
| No exact name match | 241 |
| Total | 331 |

The screen matches trimmed control names to instantiated concrete
`navName` or `navNameShort` values. It flags kind, numeric unit, required
tag presence and basic history differences. It does not resolve abbreviations,
equipment context, slot overrides, enum labels, precision, all unit aliases
or COV thresholds. Missing matches do not prove missing functionality.
Review each row in its equipment context before claiming DFCM conformance.

## Before distribution

Resolve conflicting licensing notices, run both CI platforms on the reviewed
commit, verify the ZIP in a clean work directory, and test a representative
site copy following [the migration guide](MIGRATION.md). The preview should
remain a prerelease pending equipment mapping and history review.
