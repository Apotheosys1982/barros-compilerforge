# Language-neutral computational contract v1.0

Status: proposed. Canonical input/output semantics for the inaugural experiment are defined here; no Blood source or compiler test exists yet.

## EXP-001: deterministic transaction classifier

The pure operation receives a JSON object containing `id` (ASCII identifier, 1–64 characters; A–Z a–z 0–9 underscore or hyphen), `expected_qty` and `proposed_qty` (integers 0–1,000,000 inclusive), `revision`, `current_revision` (integer 0–1,000,000), `approved` (Boolean), and `seen_ids` (array of valid identifiers). Reject missing, null, fractional non-integers, out-of-range, Boolean-as-number, unknown keys, duplicates in seen_ids, or extra fields as INVALID_INPUT. JSON producers must reject duplicate object keys before decoding. Input IDs are case-sensitive. The contract is not a transaction engine and exposes no actuator.

Return exactly `{"status": "...", "eligible": false/true}`. Validate structure first (INVALID_INPUT), then apply ordered rules:
1. id appears in seen_ids -> DUPLICATE.
2. revision differs from current_revision -> STALE_REVISION.
3. proposed_qty differs from expected_qty -> QUANTITY_MISMATCH.
4. approved is false -> APPROVAL_REQUIRED.
5. Otherwise -> ELIGIBLE_SIMULATION (eligible=true).

All other outcomes eligible=false. The operation is deterministic, pure, does not modify inputs, state, approval or records, does not contact a network or infer credentials. An approval flag in a fixture is synthetic and not actual execution authority; a caller must separately authenticate current approved target/revision before any external action. No side effects in any case. Numerical bounds prevent overflow for this contract; language adapters must enforce exact integer semantics rather than coercing strings.

## EXP-002: pairwise distance / carried loop

Inputs integer coordinate pairs, max 16 points, each coordinate within ±1,000; nondecreasing round bounds n (0..array length). In reset mode initialize outer i=0 each round. In carry mode initialize i=0 once. For each round, while i<n, visit j=i+1..n-1 exactly once per ordered index pair and append squared integer distance; increment i once after inner loop, even if no inner iterations. Return for each round ordered pair list [i,j,d2], sum and terminal i. No sqrt, overflow/wrapping or floating rounding; max distance squared 8,000,000, sum <= 960,000,000 per bound. Empty and repeated bounds are valid. No mutation except local counters. Invalid input raises INVALID_INPUT and returns no trace. Carry mode intentionally does not compute all new combinations across previous points; reset mode is the full comparison oracle; outputs must match the contract, not an alternative notion of incremental distance.

## Adapter/effects
Version input/output schema separately from execution. Native ABI and Wasm interface must document numeric representation, allocation/copy/ownership, error mapping, buffer size and declared imports. State, clocks, model inference, filesystem, network and authorization are exterior providers; default forbidden for pure kernel. No secrets or production data. Verify reference expected values independent of candidate; any incompatible semantics require new contract revision and requalification, never silent coercion.

See [fixtures](../experiments/fixtures.json) and [comparative protocol](../verification/COMPARATIVE-PROTOCOL.md).
