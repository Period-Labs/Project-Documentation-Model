# Why and Design Principles

## Why

PDM exists because project meaning is otherwise lost even when documents themselves remain.

A project accumulates requirements, decisions, assumptions, plans, implementations and verification results across different times, people and AI agents. Plain files can preserve text, but they do not by themselves preserve which document is current, why a decision exists, what it depends on, what it replaced, what must be updated after a change, or which revision an executor relied on.

PDM therefore does not primarily solve document storage. It provides a model for preserving and reinterpreting **project intent, meaning, authority, relationship and change** across humans, AI agents and time.

PDM SHOULD prevent or surface at least these failure modes:

- an obsolete document is interpreted as current;
- implementation changes without updating requirements, plans or verification evidence;
- a new document appears with no known relationship to the existing project graph;
- the reason for a decision disappears and the same question is repeatedly reopened;
- parallel executors act on different revisions without noticing;
- project-specific implicit knowledge remains trapped in one person or conversation;
- active development becomes unrecoverable because intent, partial progress, verification status, or next action exists only in an expired session or one Actor's memory;
- a new kind of document cannot be represented without changing hard-coded application logic.

## Vision

A mature PDM project is one in which a human or tool can determine, from the documentation graph itself:

- what the project currently intends to do;
- which specifications and decisions are authoritative;
- what work is planned, promoted, blocked, completed or superseded;
- why each important decision exists and what it affects;
- which documents may have become stale after a change;
- what context an executor should read before acting;
- what unfinished Work exists and how another Actor can safely resume it;
- whether parallel work used incompatible revisions;
- what documentation should be reviewed after implementation or verification;
- how an unfamiliar document can be preserved and classified without information loss.

Orchestrate and future agents are expected to consume the same model rather than project-specific conventions.

## Design principles

### Meaning over location

Document meaning comes from type and metadata, not directory placement.

### Preserve before interpret

Unknown types, relations and documents are retained explicitly rather than silently discarded or forced into a known category.

### Explicit over implicit

Lifecycle, authority, relations, update triggers and uncertainty SHOULD be machine-visible when they affect interpretation.

### History over overwrite

Changes in meaning or authority preserve supersession and transition evidence instead of erasing the previous state.

### Detect before break

PDM detects inconsistency, stale dependencies, unresolved relations and revision conflicts before they silently corrupt downstream work.

### Repair with evidence

Automatic repair is limited to deterministic, reversible changes supported by explicit evidence. Semantic interpretation remains reviewable.

### Human and machine parity

Human-readable specifications and machine-readable contracts describe the same normative model. Neither is an optional shadow of the other.

### Extensible by definition

New document types, lifecycles and relations SHOULD be introducible through validated definitions rather than hard-coded branching in consumers.

### Project independent

The core model does not depend on a programming language, framework, project-management methodology or directory layout.

### Revision-aware collaboration

Parallel work records or verifies the revisions on which it depends and detects when those revisions change before integration.

### Recoverable development

Active Work SHOULD survive replacement of its current human, agent, workstation, or session. Incomplete, interrupted, blocked, and uncertain states are valid states when they truthfully represent the project. The model SHOULD preserve enough durable meaning for another Actor to determine the latest reliable state and the next safe action.

## Derivation requirement

Every normative PDM specification MUST state its rationale: which failure mode or design principle it exists to address.

A proposed rule that cannot be traced to the Why, Vision or Design Principles SHOULD NOT be added to Core without an explicit justification.

The expected derivation chain is:

```text
Why
  -> Design Principle
    -> Requirement
      -> Specification / Registry Rule
        -> Validation / Audit Finding
          -> Repair or Human Review
```

## v0.1 success criteria

PDM v0.1 is operationally usable when:

- a new DocumentType can be defined and validated without changing consumer code;
- individual documents and the graph can both be validated;
- supersession, promotion and stale-dependency failures can be detected;
- unknown documents and uncertain relations can be preserved without pretending certainty;
- humans can create compliant documents from the written specification;
- Orchestrate can mechanically select current relevant documents and their revisions;
- revision conflicts between parallel executors can be detected;
- the model has been exercised against multiple materially different projects.
