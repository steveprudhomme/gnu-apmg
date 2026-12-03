# ADR-0002: process private data locally

[Français](0002-local-first.md)

**Status: proposed.** An ADR is an architecture decision record.

## Context

Photos, positions, identities and recognized text can be private.
Analysis must not depend on sending them to a remote service.

## Proposal

Acquire models before analysis through explicit choice.
Use local tools and do not send coordinates to a public service.
Evaluate a local dataset if geocoding is developed.

## Consequences

Installation requires more storage and preparation.
A network-disabled trial must check the relevant operations.
Blocking Python connections in OCR does not prove whole-system isolation.
Synchronization software remains independent of the engine.
Read [privacy](../../../PRIVACY.en.md) and the [current architecture](../overview.en.md).
