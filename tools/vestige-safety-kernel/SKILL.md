---
name: vestige-safety-kernel
description: Drive Vestige's deterministic Rust safety kernel, causal proof engine, and tamper-evident BLAKE3 audit ledger across coding sessions. Use when verifying destructive shell gates, walking causal history after test or build regressions, inspecting Chesterton's Fence edit blocks, recording code-anchored architectural decisions, or validating offline in-toto DSSE proof-carrying PRs.
---

# Vestige Safety Kernel & Causal Proof OS

Vestige is a native Rust execution-safety kernel and causal proof engine for coding agents. It evaluates 102+ pre-execution rules locally in under 10ms, seals decisions and commit receipts into a BLAKE3 hash-chained ledger called Strata, and signs test runs as Ed25519 in-toto Statement v1 DSSE envelopes for offline PR verification.

## Core Loop

1. **Hydrate repo invariants at session start:** Run `session(action="start")` so active rules, intentions, and live reflex state load before modifying files.
2. **Walk cause before editing guarded code or retrying failures:** Whenever a build breaks, a test fails, or Chesterton's Fence blocks an edit to previously repaired code, run `causal_walk` from the failing handle or file path instead of guessing fixes in a loop.
3. **Inspect Operator stops transparently:** When a shell command is stopped by `vestige-hook`, call `precedent(query="stops")` to inspect the signed BLAKE3 receipt rather than trying alternate shell flags to evade the check.
4. **Anchor verified resolutions back to code:** After verifying a fix, record it with `remember(action="save", ...)` anchored to the exact file paths and retire any superseded claims with `curate`.

## Verifying Proof-Carrying PRs Offline

```bash
# Inspect local Strata ledger integrity offline
vestige strata-verify "$VESTIGE_DATA_DIR"

# Run the local MCP server over stdio
vestige-mcp
```

In GitHub Actions, pair local signed test witnesses with `samvallad33/proof-carrying-pr-action@v1` to block PRs that lack a green Ed25519 `did:key` witness bound to the git tree hash.
