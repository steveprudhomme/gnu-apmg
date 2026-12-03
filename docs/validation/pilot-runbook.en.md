# Run another private pilot

[Français](pilot-runbook.md)

Prerequisites: [ready installation](../../INSTALL.en.md), private copies, free space and an independent backup.
A first 200-copy pilot is recorded; that success does not automatically authorize another trial on all originals.

1. Select the copy folder to analyse.

   Expected result: the corpus contains 100 to 200 files selected under the [protocol](pilot-protocol.en.md).

2. Select an output folder outside photos and Git.

   Expected result: database, manifest and records cannot enter the public repository.

3. Check ExifTool with the synthetic test script.

   ```powershell
   & .\scripts\Test-ExifTool.ps1
   ```

   Expected result: the real ExifTool test passes; any skipped tests are identified.

4. Record initial fingerprints using the [inventory tutorial](../tutorial/phase-1.en.md).

   Expected result: every expected file has a private record.

5. Run the scan with an explicit ExifTool path.

   Expected result: exit code is `0`; any code `2` requires error review.

6. Read the report using the tutorial's `report` command.

   Expected result: counts match the independent list.

7. Compare final fingerprints with the initial record.

   Expected result: no unexplained difference.

8. Write an aggregate report without private identifiers.

   Expected result: only counts, versions, summarized errors and limits can be shared.

Eligible files follow extensions in `photosemantique/inventory.py`.
A SQLite database does not back up photographs.
Low space, a source change or systematic access errors require stopping for diagnosis.
Folder synchronization software can transfer files independently of GNU APMG.

![Pilot copies are checked before and after scans.](../images/exiftool-validation.svg)

The recorded trial contains 100 HEIC, 50 JPG and 50 PNG, with ExifTool 13.63.
Fingerprints remained unchanged. Databases, paths, copies and journals remain private.
[Phase 2](../tutorial/phase-2.en.md) and [export](../tutorial/export-xmp.en.md) have their own conditions.
