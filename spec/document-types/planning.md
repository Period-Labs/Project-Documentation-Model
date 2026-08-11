# Planning Document Types

Planning is a family of document types rather than a directory.

## Overview

Planning documents describe future work and intent. They are not normative specifications.

A planning document may be precise enough that the next execution step is obvious, but its existence, lifecycle state, or promotion relation does not by itself authorize execution. Execution authorization belongs to the surrounding project or organizational workflow unless a separate PDM contract explicitly models it.

## Types

### Roadmap
- Purpose: Describe long-term direction and major phases.
- Answers: Where are we going? In what order?
- Does not answer: Detailed implementation steps.

### Milestone
- Purpose: Define measurable checkpoints.
- Answers: What constitutes completion?

### Plan
- Purpose: Describe how to achieve a specific objective.
- Answers: Sequence of work, assumptions, dependencies.

### Release Plan
- Purpose: Define the scope and order of a release.

### Backlog
- Purpose: Collect candidate work items.
- No guarantee of implementation.

## Common Metadata

- type
- status
- owner
- priority
- dependencies
- review_cycle

## Backlog item completeness

A Backlog is a managed collection. Work discovered during implementation, review, verification, release preparation, or another execution activity MUST NOT become authoritative project work merely because it appears in a pull request description, issue, TODO comment, chat transcript, or execution log.

When explicitly identified unfinished or follow-up work is intended to remain part of Project Documentation, it MUST be reconciled through one of these outcomes:

1. represented by an existing managed Backlog item;
2. added as a new managed Backlog item;
3. promoted into a Plan, Milestone, Release Plan, or other registered planning target with the corresponding structured promotion relation; or
4. explicitly rejected, cancelled, or archived according to the applicable lifecycle, with rationale retained where the project requires it.

For an item that moves beyond `candidate`, the project SHOULD record enough completion criteria to determine when the item may legitimately become `completed`. The exact body syntax is profile-specific, but completion MUST NOT be inferred solely from a merged pull request, closed issue, or successful command run.

A source such as a pull request or issue MAY provide evidence for a Backlog update, but it does not replace the managed item identity `<document-id>#<item-id>`.

## Interpretation

Document type determines interpretation. Storage location does not.

Planning lifecycle and execution authority are separate concerns. Implementations MUST NOT infer permission to execute work solely from a planning document becoming active, promoted, approved as documentation, or otherwise structurally complete unless the project's execution policy explicitly says so.
