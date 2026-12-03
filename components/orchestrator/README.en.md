# Component: Orchestration: future design

[Français](README.md)

**Status in 0.3.0a3:** The general orchestrator remains planned. Scripts already sequence some steps.

| Item | Reference |
| --- | --- |
| Actual code | `photosemantique/inventory.py` pour le scan / for scanning |
| Input | Local configuration and tasks to process, under the future design. |
| Output | Step state and recovery, still to specify. |

An orchestrator coordinates operations. Existing scripts do not yet provide a general queue with recovery for every step.

JSONL contains one JSON record per line. Private results remain outside Git.
Originals remain unchanged.

Read the [operation guide](../../docs/tutorial/phase-1.en.md), [actual contracts](../../docs/architecture/contracts.en.md) and [overview](../../docs/architecture/overview.en.md).
