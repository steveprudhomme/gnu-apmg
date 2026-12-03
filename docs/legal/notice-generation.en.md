# Check the NOTICE file

[Français](notice-generation.md)

`NOTICE` collects attributions from the [design manifest](../../third_party/manifest.json).
It does not automatically detect installed dependencies.
Run commands from the project root.

1. Check the existing file without changing it.

   ```powershell
   python scripts/generate_notice.py --check
   ```

   Expected result: the check passes when `NOTICE` matches the manifest.

2. Regenerate `NOTICE` only after a reviewed manifest change.

   ```powershell
   python scripts/generate_notice.py
   ```

   Expected result: attributions reflect that manifest.

Before distribution, a software bill of materials (SBOM) must describe actually included packages, models and binaries.
The current check replaces neither that list nor licence review.
Read the [licence inventory](licenses.en.md) and [release conditions](../release-checklist.en.md).
