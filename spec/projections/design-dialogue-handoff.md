# Design Dialogue Handoff Projection

## Purpose

Define a repository-local coordination surface for asynchronous work between multiple actors (human, ChatGPT, Claude, other agents) without turning coordination messages into canonical design documentation.

The projection exists to eliminate manual copying of long instructions and reports while preserving a durable handoff history.

## Canonical path

A repository MAY expose:

`docs/design-dialogue/CURRENT.md`

as the stable entry point for the actor currently receiving work.

The path is intentionally stable. A human should be able to tell another actor only:

`docs/design-dialogue/CURRENT.md`

and expect that actor to recover the current assignment.

## Authority

`CURRENT.md` is a coordination projection, not a PDM DocumentType and not canonical design authority.

It MUST NOT contain the only authoritative copy of a specification, decision, requirement, Manner, Code, or other durable project knowledge.

Detailed design reasoning belongs in `design.dialogue`; accepted outcomes belong in their canonical PDM documents.

## Required content

CURRENT SHOULD contain only the information required for the next actor to continue safely:

- current state;
- actor/role expected to act next, when relevant;
- exact work-order or dialogue paths to read;
- execution instruction;
- stop condition;
- permission boundary for routine repository operations;
- result/report location;
- blockers requiring human judgment.

Long analysis SHOULD be written to the referenced repository artifact rather than embedded in CURRENT.

## Bidirectional handoff

The receiving actor MUST update CURRENT after completing or blocking the work.

The update should contain:

- completed / blocked / awaiting-review state;
- commit SHA and branch when applicable;
- result artifact paths;
- unresolved blocker or human decision, if any;
- next recommended artifact/path to read.

This makes CURRENT a mailbox-like projection shared by actors rather than a one-way instruction file.

## History

Before materially replacing CURRENT, preserve the previous handoff state under:

`docs/design-dialogue/handoff-history/`

Recommended naming:

`YYYY-MM-DDTHHMMSS-<from>-to-<to>-<subject>.md`

History records preserve what was handed off and what result came back. They are coordination history, not substitutes for the underlying Design Dialogue or canonical documents.

An implementation MAY generate history automatically from CURRENT transitions.

## Repository-operation permissions

CURRENT MAY explicitly grant routine operations required by the work order, for example:

- pull/fetch latest origin;
- create/edit files within the repository;
- run tests;
- create coherent commits;
- push completed work to a named branch such as `origin/main`.

If push is authorized by the work order, the actor SHOULD NOT ask again solely because the human supplied only the CURRENT path. The authorization travels through the repository artifact.

Destructive operations, credential changes, production deployment, external publication, or actions outside the granted repository scope still require their own authority.

## Failure and interruption

Interrupted or partially completed work is a valid state.

If an actor cannot continue, it MUST write the blocker and current durable state to CURRENT before stopping when possible. It must not mark the handoff complete merely because execution stopped.

## Relation to Design Dialogue

CURRENT coordinates work **about** Design Dialogues and other PDM artifacts.

Typical flow:

`Actor A writes work order -> CURRENT points to work order -> Actor B executes -> B writes detailed result/dialogue -> B updates CURRENT -> previous CURRENT archived -> Actor A reviews result`

The coordination projection can therefore change frequently without polluting the design-history model.

## Offline requirement

CURRENT and its referenced local artifacts SHOULD contain enough pointers and state for the repository to remain intelligible offline.

External repositories may remain authoritative for shared models such as PDM or Codes, but the handoff must not consist only of an inaccessible web URL.

## Validation

A conforming handoff must allow a new actor, given only the repository and the stable CURRENT path, to determine:

1. what to read;
2. what to do;
3. what operations are authorized;
4. when to stop;
5. where to write detailed results;
6. what to put back into CURRENT.

If any of these require reconstructing instructions from chat history, the handoff projection is incomplete.
