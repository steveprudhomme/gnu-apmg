# GNU Automatic Picture Metadata generator (GNU APMG)

[Français](README.md) · [Changes](CHANGELOG.md) · [GPL-3.0-only](COPYING)

**Development pre-alpha 0.3.0a2.** A local photo documentation prototype, intended to preserve useful metadata independently of the application. The name does not imply official GNU project affiliation. Python's historical module name remains `photosemantique`.

Implemented: recursive read-only inventory, exact SHA-256 duplicate detection, ExifTool extraction and SQLite; experimental HEIC preparation, local Ollama Qwen3-VL vision and PaddleOCR; IPTC/Getty taxonomy browsing; human keyword review; reversible XMP keyword export on new copies. A 200-copy inventory pilot included 100 HEIC. Small vision/OCR trials do not establish general accuracy. The prepared digiKam compatibility test still awaits visual and round-trip verification.

Version 0.3 adds [human-reference evaluation and local text search](docs/tutorial/evaluation-search.en.md). Templates leave human references unset. Object precision/recall/F1, OCR CER/WER and human description ratings have explicit coverage and undefined-value handling. SQLite FTS5 retrieves suggested observations with provenance; ranking does not validate them. An offline bilingual annotation page provides optional private previews and deliberate reference export. There is no vector/semantic search yet. Latest local suite: 73 tests, 71 passed, 2 skipped for symbolic-link permissions.

No implemented face recognition, reverse geocoding, event-inference engine, complete photo-management Web application or embedded metadata writer. Original images are not modified. Private photos, annotations, GPS and biometric data must remain outside Git; image copies retain their original embedded metadata and are still private.

Use Python 3.12+; follow the [French installation guide](INSTALL.md) and the bilingual [evaluation/search tutorial](docs/tutorial/evaluation-search.en.md). Phase 2 extras and model installations are optional and separate. Test with `python -m unittest discover -s tests -p 'test_*.py'`; real ExifTool tests are optional when that tool is absent. [ROADMAP](ROADMAP.md) distinguishes implemented milestones from plans. Binaries, models and private pilot data are not distributed in this repository. A signed production release and demo video are not available.
