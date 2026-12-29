# Utah 0.0.6 preview validation

SkySpark and Haxall 4.0.7 use the same six library sources. The build runs
the Xeto CLI and separately calls the GitHub adapter's manifest parser and
`compileLibZip` with the direct files in each library directory. It installs
the base first in a temporary environment. It loads both sets of binaries
without Utah source and compares their point inventories.

Checks cover 714 concrete points and 2,114 equipment point slots, including
display names, point kinds, conflicting roles, and selected references, stages,
units and history policies. These are synthetic checks. They do not exercise
a customer's credentials, live site data or the remote release index.
Use the [installer checks](README.md) after publication.

## Appendix F screening

Use the [DFCM High Performance Building Program](https://dfcm.utah.gov/construction-management/high-performance-building-program/)
link to HPBS Appendix F dated June 17, 2019. The optional script checks the
workbook hash and reads the ten equipment sheets without changing the file.

```sh
python scripts/build.py
python -m pip install openpyxl
python scripts/audit_dfcm.py appendix.xlsx .build/points-haxall-4.0.7.tsv
```

| Result on the baseline | Point rows |
| --- | ---: |
| Single name match, no flagged differences | 35 |
| Single name match with differences | 39 |
| Multiple candidates | 16 |
| No exact name match | 241 |
| Total | 331 |

The screen matches trimmed control names to instantiated concrete
`navName` or `navNameShort` values. It flags kind, numeric unit, required
tag presence and basic history differences. It does not resolve abbreviations,
equipment context, slot overrides, enum labels, precision, all unit aliases
or COV thresholds. Missing matches do not prove missing functionality.
Review each row in its equipment context before claiming DFCM conformance.
