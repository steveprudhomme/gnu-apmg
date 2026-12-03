# ADR-0001: modular monolith

[Français](0001-modular-monolith.md)

**Status: proposed; partial implementation is observable in code.**
An ADR is an architecture decision record.

## Context

A maintainer must be able to test operations without administering multiple servers.
The current Python package already groups modules with distinct roles.

## Proposal

Keep one repository and documented command interfaces.
Exchange JSONL files, with one JSON record per line, when this separation helps processing.
Ollama remains a separate local process.

## Consequences

Installation and tests require fewer services.
Shared imports require monitoring of module coupling.
Current code does not prove formal approval of this ADR.
Read the [actual architecture](../overview.en.md).
