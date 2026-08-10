# Planning Document Types

Planning is a family of document types rather than a directory.

## Overview

Planning documents describe future work and intent. They are not normative specifications.

A planning document may be precise enough that subsequent execution steps can be derived mechanically. That precision does not itself authorize execution. Document lifecycle, backlog promotion, scheduling, and permission to execute are separate concerns unless a project explicitly defines an authorization mechanism outside the PDM document lifecycle.

## Types

### Roadmap
- Purpose: Describe long-term direction and major project stages.
- Answers: Where are we going? In what order?
- Stage vocabulary is project-selected. `Phase`, `Horizon`, `Milestone`, or another consistent term may be used when it expresses the project's sequencing model.
- Does not answer: Detailed implementation steps or whether execution is authorized.

### Milestone
- Purpose: Define measurable checkpoints when a project needs independently addressable checkpoints.
- Answers: What constitutes completion?
- A Roadmap does not need to use the word `Milestone` merely because the `planning.milestone` type exists.

### Plan
- Purpose: Describe how to achieve a specific objective.
- Answers: Sequence of work, assumptions, dependencies.
- Does not authorize execution merely by becoming active.

### Release Plan
- Purpose: Define the scope and order of a release.
- Does not authorize deployment merely by becoming active or complete.

### Backlog
- Purpose: Collect candidate work items.
- No guarantee of implementation.
- Promotion records planning progression, not permission to execute the promoted work.

## Common Metadata

- type
- status
- owner
- priority
- dependencies
- review_cycle

## Interpretation

Document type determines interpretation. Storage location does not.

Planning lifecycle expresses the state of planning information. It MUST NOT be interpreted as an execution-authorization state unless a separate project policy explicitly maps planning states to authority.
