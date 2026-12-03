# Component: Vocabularies and concepts

[Français](README.md)

**Status in 0.3.0a3:** Vocabulary consultation and lexical review are implemented. The relationship graph remains planned.

| Item | Reference |
| --- | --- |
| Actual code | `photosemantique/taxonomy.py`, `review.py` |
| Input | Frozen public vocabularies and private observations for review. |
| Output | Candidates then explicit decisions in a separate database. |

A concept is an identified subject in a vocabulary. A shared word does not prove equivalence between concepts.

JSONL contains one JSON record per line. Private results remain outside Git.
Originals remain unchanged.

Read the [operation guide](../../docs/tutorial/revue-mots-cles.en.md), [actual contracts](../../docs/architecture/contracts.en.md) and [overview](../../docs/architecture/overview.en.md).
