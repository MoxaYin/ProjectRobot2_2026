# Roles and branches

| Role | Branch | Responsibility | Merge rule |
|---|---|---|---|
| Product Owner | `product-owner` | Backlog, priority and acceptance criteria. | Merge to `main` after review and keep the branch. |
| Scrum Master | `scrum-master` | Sprint boundaries, tracking, review and retrospective. | Merge to `main` after review and keep the branch. |
| Developer | `developer` | Source, tests, integration notes and technical evidence. | Merge to `main` after tests and keep the branch. |

## Merge procedure

Use `git merge --no-ff` so the history records each accepted role contribution. Verify all four branch names after the final merge with `git branch --list` and `git log --graph --all`.

## Ethics of role separation

One student performs all roles in this individual project. Separate branches make the responsibility of each contribution visible. The Product Owner does not mark an acceptance condition complete without the evidence recorded by the Developer.
