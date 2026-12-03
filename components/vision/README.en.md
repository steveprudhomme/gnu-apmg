# Component: Local vision

[Français](README.md)

**Status in 0.3.0a3:** Experimental. Two HEIC trials out of three produced accepted responses; one truncated response was rejected.

| Item | Reference |
| --- | --- |
| Actual code | `photosemantique/phase2.py` |
| Input | Checked derivative and local `qwen3-vl:8b` model through Ollama. |
| Output | Suggested descriptions and objects in JSONL. |

Status remains `suggested` and confidence `null`. No trial establishes general accuracy.

JSONL contains one JSON record per line. Private results remain outside Git.
Originals remain unchanged.

Read the [operation guide](../../docs/tutorial/phase-2.en.md), [actual contracts](../../docs/architecture/contracts.en.md) and [overview](../../docs/architecture/overview.en.md).
