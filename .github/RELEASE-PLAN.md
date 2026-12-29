# Publishing a SkySpark preview

1. Review changes in a pull request. Update `src/xeto/xeto-build.props`,
   the migration guide and release notes. Keep the six folders directly
   under `src/xeto/` on the commit to publish.
2. To request publication, change `.github/preview-version` to the new
   numeric version in the same change. Leave it empty for development
   without a release. A change to this file requests a public prerelease.
3. Review the Windows and Linux results. After merge to main, both jobs
   run again. Only a change to the request file with a matching version
   enables publication. The workflow verifies checksums and the manifest,
   creates a new vX.Y.Z tag at that commit, and publishes a GitHub prerelease.
   It will fail on an existing tag. Never overwrite old tags or assets.
4. Verify the new release through the SkySpark 4.0.7 installation preview
   described in the README. Check the selected version and dependencies.
   The GitHub adapter indexes numeric release tags, including prereleases.
   Older library names remain visible from historical releases.

Local packaging requires a clean commit and a fresh `dist/v<version>/`
directory. Keep vendor binaries, project data and credentials out of Git.
