# Utah Xeto 0.0.5 preview — SkySpark 4.0.6

- Fixed the DX cooling status point so it inherits only the sensor role.
- Set a numeric kind on 13 water energy, power and cooling capacity points.
- Added an experimental Haxall 4.0.7 source check. The ZIP targets 4.0.6.
- Added `navNameShort` and `navNameLong` defaults to all concrete points, with
  equipment-specific names for repeated components and generic measurements.
- Preserved legacy `navName` values while correcting copied names in the new
  short-name tags.
- Added compiled-library checks for naming coverage, instantiation, formatting,
  and uniqueness within equipment models.

Existing records are not automatically backfilled. The new name slots are
required for strict conformance; see `MIGRATION.md` and `POINT-NAMING.md`.

## Earlier development version 0.0.4

Initial consolidation of the consolidated SkySpark 4 libraries. Requires the
4.0.6 baseline and sys/ph 5.0.x; these artifacts are not compatible with SkySpark 3.

- Six libraries: `utah`, `utah.ahu`, `utah.terminal`, `utah.hotwater`,
  `utah.chilledwater`, and `utah.meter`.
- Retains additional AHU/VAV point definitions from the unpublished SkySpark 3 work.
- Public build toolchain, Windows/Linux CI, isolated compiled-library loading,
  version checks, commit manifest, and SHA-256 checksums.
- Updated installation/contribution documentation and consistent AFL-3.0 licensing.
- SkySpark 3 work is preserved on `legacy/skyspark3`.

Download the ZIP for the complete `lib/xeto/` bundle. Read `MIGRATION.md` before
upgrading: qualified names changed, and existing records are not migrated
automatically. The models remain under active development. Validate equipment
semantics and required points in your own test project before production use.
