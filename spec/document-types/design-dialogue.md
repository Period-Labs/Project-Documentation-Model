# Design Dialogue

## Rationale

PDM preserves project meaning across humans, agents and time. A material design result is often preceded by competing proposals, contradictions, rejected alternatives and unresolved questions. Keeping only the final specification destroys the reasoning needed to review that result later; treating the discussion itself as the specification makes exploratory statements accidentally authoritative.

Design Dialogue exists to preserve this intermediate design reasoning while maintaining a strict authority boundary between exploration and canonical Project Documentation. It derives from the PDM principles **History over overwrite**, **Preserve before interpret**, **Explicit over implicit**, and **Human and machine parity**.

## Purpose

A `design.dialogue` document records a bounded design question and the reasoning path around it: proposals, reviews, contradictions, alternatives, open questions, outcomes, and the documents into which accepted meaning was canonicalized.

A Design Dialogue answers:

> What was explored, why, what remained uncertain, what was accepted or rejected, and where did the accepted result become authoritative?

A project MAY use a directory such as `docs/design-dialogue/<topic>/` as a convenient projection. Directory placement is not normative; PDM meaning comes from type, metadata and relations.

## Non-purpose

A Design Dialogue:

- is not the canonical specification;
- is not a substitute for `architecture.decision` when a material decision has become authoritative;
- is not an execution plan, backlog or progress report;
- is not a raw chat transcript merely because the source reasoning happened in a conversation;
- must not erase rejected, superseded or unresolved reasoning when that history materially explains the design;
- must not force exploratory claims into false certainty.

Raw conversations, agent transcripts, Issue threads and PR discussion remain source media. They become Project Documentation only when reconstructed into a bounded Design Dialogue with explicit interpretation and provenance.

## Interpretation and authority

`design.dialogue` is non-normative.

Statements inside a Design Dialogue MUST NOT override an active `specification.core`, `architecture.decision`, or other normative document. When an outcome is accepted, the authoritative meaning MUST be extracted or incorporated into the appropriate canonical DocumentType. The Design Dialogue then records that canonicalization rather than becoming authoritative itself.

Chronology matters for understanding the reasoning path, but later exploratory text does not automatically supersede canonical documentation.

A consumer SHOULD distinguish at least these reasoning states inside the body:

- **proposal** — a candidate design;
- **review** — evaluation of a proposal or current design;
- **contradiction** — an identified incompatibility or tension;
- **open-question** — a question intentionally unresolved;
- **outcome** — an accepted, rejected, deferred or superseded result.

These are reasoning roles within a Design Dialogue, not separate PDM DocumentTypes in v0.1. If operational use demonstrates that one requires independent identity, lifecycle, authority or cross-document relations, it SHOULD be proposed as a new DocumentType rather than inferred from folder names.

## Required sections

### Context

State the design area, existing authoritative documents and source material needed to interpret the discussion.

### Question

Define the bounded question or set of tightly coupled questions being explored.

### Exploration

Preserve materially distinct proposals, reviews, contradictions, counterexamples, assumptions and unresolved alternatives. Attribution or source references SHOULD be retained when they affect interpretation.

### Outcomes

For each material issue, record its disposition as accepted, rejected, deferred, superseded or unresolved, together with the reason when known.

### Canonicalization

Identify where accepted outcomes became authoritative. If canonicalization has not happened, say so explicitly and identify what remains to be updated.

## Relations

The type introduces four directional relation names:

- `explores` / `explored_by` — the dialogue investigates the target document, model or design subject;
- `resolves` / `resolved_by` — the dialogue records reasoning that resolved a bounded question represented by another document;
- `informs` / `informed_by` — accepted or useful reasoning contributes to another document without claiming authority;
- `conflicts_with` — the dialogue exposes a material contradiction with another document.

`related_to` is permitted when a stronger relation cannot yet be justified. `supersedes` is permitted for a later Design Dialogue that replaces the interpretation of an earlier Design Dialogue; it does not supersede a canonical specification merely by discussing it.

Canonical documents MAY continue to use existing relation types. PDM does not require every canonical target type to add `informed_by` immediately merely because a Design Dialogue cites it; consumers must not invent an inverse edge that the target type does not allow.

## Lifecycle

Design Dialogue uses the knowledge lifecycle.

- `draft`: exploration is being reconstructed or is incomplete.
- `active`: the dialogue is a valid record of an ongoing or completed design exploration.
- `deprecated`: retained but no longer recommended as the primary reasoning record.
- `superseded`: replaced by a later Design Dialogue.
- `archived`: retained only as historical material.

Completion of a design question does not require archiving the dialogue. An active dialogue may remain the historical reasoning record after its accepted outcomes have been canonicalized.

## Update triggers

Review or update is triggered when:

- the bounded design question is materially reframed;
- a new proposal changes the alternatives under consideration;
- a contradiction with authoritative documentation is discovered;
- an outcome changes disposition;
- accepted meaning is canonicalized or its canonical target changes.

Design Dialogue has no periodic review requirement by default. Staleness is event-driven.

## Canonicalization rule

A design exploration is not complete merely because an outcome was selected.

For every accepted normative outcome, the author or agent MUST either:

1. update/create the appropriate canonical Project Documentation and record it in **Canonicalization**; or
2. explicitly record that canonicalization is pending.

Rejected and unresolved outcomes SHOULD remain in the Design Dialogue when they materially constrain future interpretation.

This gives the flow:

`source conversation / observation -> Design Dialogue -> accepted outcome -> canonical Document -> implementation / verification`

The source conversation is evidence of what was said. The Design Dialogue is the reconstructed reasoning record. The canonical Document is the authority.

## Representative valid example

A project debates whether a controller should own retry state. The dialogue records two proposals, a contradiction with the current state model, review results, the rejected alternative, and an accepted boundary. The accepted boundary is then written into `state-model-spec`, and the dialogue's Canonicalization section identifies that specification.

This is a valid Design Dialogue because the reasoning history is preserved without making the dialogue itself authoritative.

## Invalid / misuse example

A file called `docs/design-dialogue/retry/spec.md` contains the only statement of the production retry rule, and implementers are told to treat the latest paragraph as current behavior.

This is invalid usage because exploratory chronology has become an implicit specification and there is no canonicalization boundary.

Another misuse is copying a complete chat transcript into `design-dialogue/` without reconstructing the bounded question, dispositions and canonicalization. Storage location alone does not make a conversation PDM Documentation.

## Provisional stability and validation

`design.dialogue` enters the registry as `provisional`. It MUST be exercised in at least one materially representative project before promotion to `stable`.

The first intended validation project is Design Abstraction Model (DAM). The DAM model-completion exercise SHOULD test whether Design Dialogue can preserve:

- competing definitions of Struct / Prime / Affix / Stack / Field / Section;
- contradictions and counterexamples;
- rejected and superseded terminology;
- intentionally unresolved boundaries;
- extraction of accepted results into the DAM canonical specification.

If this exercise reveals that proposal, review, contradiction or open-question requires independent lifecycle or addressability, that finding MUST be fed back to PDM rather than solved only with a DAM-specific convention.
