# Utah Xeto for SkySpark 4.0.7

Version **0.0.6** is a preview of six consolidated equipment and point libraries
for projects using Utah DFCM Haystack conventions. The [validation report](VALIDATION.md)
covers the tested models and remaining mapping gaps. Review the
[migration guide](MIGRATION.md) before changing a project.

## Install from SkySpark

1. Use a **SkySpark 4.0.7** test project. Back up any existing project data and libraries.
2. Configure the GitHub library repository named `utah` with this URL

   `https://github.com/skyforge-labs/utah.xeto`

   The GitHub adapter uses authenticated GraphQL. Configure credentials through
   your administrator's repository settings. Keep credentials out of URLs and Git.
3. In **Install**, choose the `utah` repository. After the
   [v0.0.6 prerelease](https://github.com/skyforge-labs/utah.xeto/releases)
   is published, select `utah` and the domains you need at **0.0.6**.
   All five domains require the matching base version.
4. Review the plan and verify the selected versions before installing.
   Load the required libraries in the project and test representative records.

If only 0.0.2 appears, check the release list and runtime version. SkySpark
reads directories under `src/xeto` on GitHub release tags and caches its index.
A merge alone does not update that index. Reopen the installer with a fresh
repository session after publication. Legacy `utah.points` and `utah.equips.*`
can still appear because earlier releases remain available. Do not mix them
with the consolidated models. Check the version even if the UI labels it stable.

For a read-only check in Axon, use the configured repository name.

```axon
libSearch("utah", "utah")
libVersions("utah", "utah.ahu")
libInstall("utah", ["utah-0.0.6", "utah.ahu-0.0.6"], {preview})
```

## Libraries

| Library | Contents |
| --- | --- |
| `utah` | Shared markers, equipment bases, points, and history policies |
| `utah.ahu` | Air handlers, exhaust/supply/relief fans, CRACs, humidifiers |
| `utah.terminal` | VAVs, fan coils, mini-splits, unit heaters, heat pumps |
| `utah.hotwater` | Hot water and steam plants, boilers, domestic hot water |
| `utah.chilledwater` | Chilled water plants, chillers, cooling towers |
| `utah.meter` | Electricity, gas, and water meters |

Every domain library depends on `utah` and the standard libraries, not another
Utah domain. Shared definitions belong in `utah`.

Points provide compact `navNameShort` and descriptive `navNameLong` defaults.
See [Point naming](POINT-NAMING.md) for the convention, equipment-specific names,
and validation. Existing `navName` values remain available.

## Offline installation

Download `utah-xeto-0.0.6-skyspark-4.0.7.zip` and verify its SHA-256 against
`SHA256SUMS` from the same release. Stop the test runtime and copy the six
files from the archive's `lib/xeto/` into the work directory's `lib/xeto/`.
Preserve unrelated files. Restart and check installed versions. Use a work
directory without competing Utah sources. Never copy 4.0.6 binaries into
4.0.7 or overwrite an active project's files.

## Build and verify

Clone the repository as its own work directory. The checkout root contains
`src/xeto/`. Nesting the entire repository inside another `src/xeto/` adds
an extra directory level. Use Java 21+ and Python 3.10+.

```sh
git clone https://github.com/skyforge-labs/utah.xeto.git
cd utah.xeto
python -m unittest discover -s tests -v
python scripts/build.py
python scripts/build.py --runtime /path/to/skyspark-4.0.7
```

The default build downloads checksum-pinned Haxall 4.0.7. The last command
uses a local SkySpark distribution instead. Both build in temporary work
directories and test direct compilation and the GitHub installer compiler.
Use `python scripts/build.py --package` from a clean commit for offline assets.

The previous [4.0.6 development snapshot](https://github.com/skyforge-labs/utah.xeto/tree/1ecf6007d41892df2fbe1ea715370463a0d6b93e)
and [SkySpark 3 branch](https://github.com/skyforge-labs/utah.xeto/tree/legacy/skyspark3)
are available separately. Later runtime versions need their own validation.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [AFL-3.0](LICENSE)
