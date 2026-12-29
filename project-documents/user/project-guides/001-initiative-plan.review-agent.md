---
docType: initiative-plan
layer: project
project: review-agent
source: user/project-guides/000-concept.review-agent.md
dateCreated: 20261122
dateUpdated: 20261122
status: in_progress
---

# Initiative Plan: review-agent

## Source
000-concept.review-agent.md

## Index Convention
20-based (100, 120, 140). The project has one initiative today, so the gap only matters if a second is added.

## Initiatives

1. [ ] **(100) Pull-request review loop** — Everything in the concept: notice a review on a pull request, examine every finding, fix the real ones, run its own review and the project's checks, push, answer every thread, request re-review, stop after two rounds with a merge or a hand-off to a person, on github.com and GitHub Enterprise, as the right person, in a container. Dependencies: None. Status: in_progress

<!-- Status takes only: not_started | in_progress | complete | deferred | deprecated -->

## Cross-Initiative Dependencies
None. There is one initiative.

## Notes
- The concept describes one loop built in four steps ("Simple first"). Those steps are slices of this initiative, not initiatives of their own.
- The Amoeba room is not an initiative here. It is Amoeba's.
- A general kit for long-running agents is not an initiative here. If general parts are wanted later, they are added as a new initiative once this loop works.
- The architecture document is `user/architecture/100-arch.review-loop.md`. With one initiative it also serves as the project's high-level design, so there is no separate 050 document. The slice plan and the first slice share index 100.
