# Manual publication checklist — 2.0.0

This directory is prepared for manual publication. No remote repository, Git tag, GitHub Release or Zenodo record has been changed by its preparation.

1. **Update the existing GitHub repository.** Use a branch of the existing repository so its history is retained. Incorporate the contents of this directory; do not commit the delivery ZIP as a substitute for source files. Copy `GITIGNORE.template` to `.gitignore` before staging. If using the GitHub–Zenodo integration, also copy `ZENODO_METADATA.json` to `.zenodo.json`; otherwise use the visible JSON as a deposition reference. Review the diff, preserve LICENSE and attribution, and check that no generated `.runs`, environments, caches or external fixtures are staged.
2. **Verify the publication tree.** Run `python3.10 scripts/release.py integrity`. If metadata is edited, first regenerate the inventory using `python3.10 tools/package_release.py --inventory`, then rerun integrity. The final audit distinguishes the full earlier scientific rerun from checks repeated after cleanup.
3. **Create the tag and release manually.** Confirm that the proposed `v2.0.0` tag is available in the existing remote repository and that the version in VERSION, CITATION.cff, ZENODO_METADATA.json and release notes matches. Publish from the reviewed commit. Attach the reproducibility ZIP and its SHA-256 sidecar as release assets.
4. **Create a new Zenodo version.** Use the prior record associated with DOI `10.5281/zenodo.22813444` and choose New version. Confirm ownership and the previous record metadata. Upload the complete reproducibility ZIP; reserve/obtain the actual new version-specific DOI. Do not reuse the previous version DOI as though it identified the new files, and do not invent a DOI.
5. **Synchronize citation and manuscript metadata.** Enter the real version DOI in the citation/deposition metadata and the manuscript Data Availability and Code Availability statements. The supplied final manuscript still cites the old DOI. Also replace the two remaining descriptions of the simulated benchmark as “physical phantom” (Table 2 caption and Discussion opening) with “digital phantom”; the PDF itself was not edited during packaging. The figure crosswalk identifies the repository rendering corresponding to each principal manuscript figure.
6. **Repackage after metadata changes.** Run the commands below, using a new archive filename to preserve the prior artifact. Replace the staged Zenodo/GitHub asset with the final metadata-synchronized archive before publication, and verify its sidecar.

```bash
python3.10 tools/package_release.py --inventory
python3.10 scripts/release.py integrity
python3.10 tools/package_release.py --archive ../voxel-spacing-aware-pyradiomics-reproducibility-v2-final.zip
```

The packager rejects compiled artifacts and external images in the upstream source archive and omits hidden files, environments, runs and caches. It uses deterministic ZIP timestamps and refuses to overwrite an existing archive. The file manifest covers the distributed files except itself; the ZIP checksum is supplied outside the ZIP to avoid a self-referential digest.
