# Contributing

A few rules so four people can work in one repo without stepping on each other.

## Branches

- `main` only holds tagged releases. Nobody pushes to it directly.
- `develop` is where finished stories meet. It gets merged into `main` at the end
  of each sprint.
- Every story gets its own branch off `develop`, named after the story:
  `feature/FB-04-role-login`, `feature/FB-10-reserve`.
- Docs and fixes use `docs/...` and `fix/...`.

## Commits

Keep them small and start with the story ID when there is one:

```
FB-04: block recipients from donor pages
```

## Pull requests

- Open a PR into `develop` when the story (or a working stage of it) is ready.
- Link the story and any issue it closes.
- CI has to be green and one other person has to approve before merging.
- If something works but has a known gap, merge it and open an issue with the
  `known-limitation` label so it doesn't get lost.

## Definition of Done

A story is done when:

1. The acceptance criteria on the board are met.
2. It has unit tests, and the BDD scenario passes where there is one.
3. `ruff check .` and `pytest` pass locally and in CI.
4. Someone else has reviewed and approved the PR.
5. It is merged into `develop` and the board card is moved to Done.

## Releases

At the end of each sprint we merge `develop` into `main`, tag it (`v0.2.0`,
`v0.3.0`...) and add an entry to `CHANGELOG.md`.
