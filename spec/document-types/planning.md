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

## Interpretation

Document type determines interpretation. Storage location does not.

Planning lifecycle and execution authority are separate concerns. Implementations MUST NOT infer permission to execute work solely from a planning document becoming active, promoted, approved as documentation, or otherwise structurally complete unless the project's execution policy explicitly says so.
