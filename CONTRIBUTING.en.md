# Contribute to GNU APMG

[Français](CONTRIBUTING.md)

You can improve code, tests, guides or translations.
A Pull Request (PR) proposes a change for review before integration.

## Prepare a contribution

1. Choose a task in the [project issues](https://github.com/steveprudhomme/gnu-apmg/issues).

   Expected result: a specific need with no known duplicate.

2. Describe the expected result in that issue.

   Expected result: the scope is clear before work starts.

3. Prepare a limited change on a working branch.

   Expected result: differences are easy to review.

4. Check the change with fictional data.

   Expected result: useful checks pass, or their limits are explained.

5. Add the DCO sign-off to each contribution commit.

   Expected result: `Signed-off-by` uses an identity you agree to publish.

6. Open a PR targeting `main`.

   Expected result: purpose, changes, checks and effects on private data are described.

7. Reply to review comments.

   Expected result: open points have a response, without pressure on volunteers.

The Developer Certificate of Origin (DCO) certifies your right to submit the contribution.
Read the [DCO procedure](DCO.en.md) before using `git commit -s`.
A cryptographic signature does not replace this sign-off.

## Check the project

From the root, use the existing commands:

```powershell
py -m unittest discover -s tests -p 'test_*.py'
py scripts/check_repository.py
py scripts/generate_notice.py --check
py scripts/build_taxonomy.py --check
```

Tests use fictional data. Real ExifTool and some optional dependencies may be absent.
Report skipped tests; a passing check does not establish quality on private photos.

## Write and translate

Change French and English versions together.
Keep identical commands, fictional paths, units and results in both languages.
The [writing rules](docs/redaction/README.en.md) explain plain-language targets.
The [exceptions](docs/redaction/exceptions.en.md) protect licences, archives and official labels.
Each numbered step contains one action and a verifiable result.

## Protect rights and data

Keep photos, coordinates, identities, secrets, binary models and private outputs outside Git.
Third-party additions require a source, a known licence and their notices.
The DCO does not transfer copyright or authorize a unilateral licence change.
Maintainers review tests, licences, data and guides before integration.
Automatic checks do not replace that review.

## Change the structured manual

Topics and maps in `docs/dita/` are authoritative for PDF, HTML5, man and Info.
Update both languages together. Keep matching commands, paths, units and results.
Useful illustrations have alternative text and an essential description readable without images.
A `commands.dita` section with `outputclass="command"` produces a man page.
Its stable ASCII identifier sets the `.1` filename in both languages.
The `scripts/dita_text_formats.py` generator transforms content; it holds no parallel editorial text.
Do not edit generated publications directly.
The [publication guide](docs/redaction/review-tutorial.en.md) gives requirements and commands.

```powershell
python -m unittest discover -s tests -p test_dita_text_formats.py
python scripts/validate_dita.py
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1'
```

Expected result: source tests pass, then four formats per language.
Rendering checks and reader trials require separate observations.
