# Resolve an observed problem

[Lire le dépannage en français](troubleshooting.md) · [Open the manual](README.en.md)

## The program cannot find Python

1. Open the [installation guide](../../INSTALL.en.md).
2. Check the Phase 2 environment path.

Expected result: Python shows its version.
Do not delete `.venv-phase2`: this path can point to another drive.

## The output directory already exists

1. Choose a new output name.
2. Run the same command with that name.

Expected result: the previous output stays unchanged.
Do not delete private results to bypass this protection.

## Reference export asks for an annotator

1. Fill in **Annotateur / Annotator**.
2. Choose **Exporter les références / Export references**.

Expected result: the browser offers a JSON download.
Check that file before closing the page.

## The report shows `null` for a score

`null` means that the measurement is undefined.
An unannotated reference is not a wrong answer.

1. Open the [page described in the evaluation guide](../tutorial/evaluation-search.en.md).
2. Annotate only items that you checked.
3. Export the references.
4. Calculate a new report from that export.

Expected result: only filled references contribute to measurements.
A zero denominator can leave a measurement undefined.

## References no longer match the analyses

1. Use the analysis files that created the references.
2. Check their order in the command.

Expected result: the same observations and their hash are found.
Do not edit the hash manually.

## Search returns no results

1. Try a word present in an observation.
2. Remove the type filter if you used one.

Expected result: matching text appears with its `suggested` status.
`suggested` means an automatic proposal, not a validated fact.
Current search does not understand synonyms.

## digiKam does not show keywords

1. Open the [digiKam protocol](../tutorial/digikam-lab.en.md).
2. Check reading of `image.ext.xmp` files.

Expected result: sidecars are associated with laboratory copies.
Do not write to originals to fix missing metadata reading.
