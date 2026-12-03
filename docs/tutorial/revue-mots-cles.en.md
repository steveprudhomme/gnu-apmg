# Review suggested keywords

[Français](revue-mots-cles.md)

Review associates your choices with concepts: identified subjects in a vocabulary.
It uses existing analyses without running models again.
Prerequisites: [prepared Phase 2](phase-2.en.md) and private JSONL files.
Commands use PowerShell from the project root. Paths are fictional.

![Suggestions become a draft; explicit import then saves decisions.](../images/keyword-review.svg)

## Create the session

1. Create a session in a new private folder.

   ```powershell
   & .\scripts\New-KeywordReview.ps1 -Observations @('D:\EtatPrive\photo-01-vision.jsonl', 'D:\EtatPrive\photo-01-ocr.jsonl') -PreparedDirectory @('D:\EtatPrive\photo-01-prepared') -SessionDirectory 'D:\EtatPrive\revue-001' -Open
   ```

   Expected result: `review.sqlite` and `review.html` are created; the page opens.

Previews are optional and checked against their manifest.
The private page can contain photos, text and descriptions. Do not host it publicly.
Candidates come from object words, not descriptions or OCR.
Sensitive themes remain manual choices. An object can have no candidate.
Fictional example: `planeur` can suggest Getty AAT `300211102`, `gliders (aircraft)`.
The [concept definition](../ontology/GETTY-SELECTION.en.md) helps distinguish identical words with different meanings.

## Choose for each object

1. Examine the private preview.

   Expected result: you can compare the suggestion with the image.

2. Read candidate definitions.

   Expected result: their meaning is clear before selection.

3. Select relevant concepts, using manual search if necessary.

   Expected result: only intended choices are selected.

4. Choose “Valider ces mots-clés / Confirm these keywords” or “Rejeter la proposition / Reject the suggestion”.

   Expected result: a pending decision appears for this object.

You can leave a suggestion undecided.
Changing selection or notes cancels pending confirmation; confirmation is required again.
These choices do not validate complete sentences, identities or coordinates.

## Save decisions

1. Choose “Exporter mes décisions / Export my decisions”.

   Expected result: the browser downloads a draft JSON file.

2. Import that file using its actual path.

   ```powershell
   & .\scripts\Import-KeywordDecisions.ps1 -SessionDirectory 'D:\EtatPrive\revue-001' -DecisionsFile 'C:\Telechargements\gnu-apmg-decisions-EXEMPLE-r0.json' -Actor 'moi'
   ```

   Expected result: the script reports the decision count and a new revision.

3. Close the old tab.

   Expected result: the outdated page is no longer used.

4. Reopen `review.html`.

   Expected result: the new revision is visible.

The actor is a declared name, not an authenticated identity.
Import rejects an entire inconsistent batch or a different batch from an old revision.
The same batch with the same actor is recognized without duplicating events.
The database keeps history; source observations remain unchanged.
This history does not prevent every direct SQLite modification.

## Troubleshoot and continue

| Symptom | Action | Result to check |
| --- | --- | --- |
| Choices missing after reopening | Import the exported file. | The session revision increases. |
| Old revision rejected | Start from the current page. | The new draft targets the correct revision. |
| Page not regenerated after successful import | Run the render command below. | The page reflects saved decisions. |

```powershell
& .\.venv-phase2\Scripts\python.exe -m photosemantique.review render 'D:\EtatPrive\revue-001'
& .\.venv-phase2\Scripts\python.exe -m photosemantique.review status 'D:\EtatPrive\revue-001'
```

A vocabulary change requires a new session; automatic migration is unavailable.
Review has synthetic tests and simulated interactions, without complete visual validation.
Continue with [XMP export on copies](export-xmp.en.md). [Evaluation](evaluation-search.en.md) references remain separate.
