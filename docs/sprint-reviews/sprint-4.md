# Sprint 4 review — Nov 17 – Dec 7

> **Snapshot taken Dec 7, night of the sprint boundary, by Claude at Tyler's
> request.** Fact tables below are pulled directly from `gh` against the
> live repo; prose sections are left blank for Tyler to write in his own
> words, same as sprint-3.md's workflow. Three PRs were open at this exact
> boundary (#128, #134, #136) — see "Open at the boundary" below. #136
> merged the same night, just after this snapshot was taken — see "Merged
> shortly after the boundary," same convention as sprint-3.md.

## Progress this sprint — the substance

**Proposal moved:**
| Section | What changed | Where |
|---|---|---|
| Header | Authors/Repository line format fixed so the Word export's cover table fills in | proposal.md (#133) |
| §2.3, §2.4 | Synced to the four-label wording that §3/§4.5 already used | proposal.md (#133, closes #59, #115) |
| §3, §4 | Turned into prose from the specs, design docs, and implemented slice | proposal.md (#130, closes #122) |
| §4 | Sprint 4 child-task rows for #37/#38's breakdown, and #91/#101 orphan fixes | proposal.md (#113, #121) |
| §5, §6 | Project Outcomes and the CPSC 491 Timeline written | proposal.md (#132, closes #18) |
| §1.2, §3, §4 | 75 epic/story citations moved out of §3/§4 into §2 only; #106 linked; stray template line removed | proposal.md (#136, closes #135) |
| `main` | Sprint 2 + Sprint 3 released to `main` (#110) — paper and prototype both current there | main |

**Prototype moved:** _pending — Tyler to describe in his own words._

## Velocity

|                                                                                    | Story points | Stories |
| ---------------------------------------------------------------------------------- | ------------- | ------- |
| Planned (every issue carrying the Sprint 4 milestone, inferred from `sp:` labels) | 47            | 20      |
| Completed (closed as of this snapshot, Dec 7)                                     | 19            | 12      |
| Open at this snapshot (#13, #31, #32, #34, #36, #37, #38, #135; `sp:`-bearing issues only) | 28 | 8 |

12 completed + 8 open = 20 planned. Child tasks under a story (#91, #117,
#118, #119) and #125, which has a parent (#32) so correctly carries no
`sp:` of its own, are real Sprint 4 work but carry no points, so they're
excluded
from this table by design, not dropped by mistake.

## Completed (merged PRs, #113 onward — PRs merged in the first hours of Nov 17 were Sprint 3's own crunch overflow and are already counted in sprint-3.md)

| Story/task                                              | Owner                  | PR   | Merged (UTC)     |
| -------------------------------------------------------- | ---------------------- | ---- | ---------------- |
| #111 Fix orphaned issues #91/#101, link §4               | @TylerWard741          | #113 | Nov 19            |
| #112 Update course files to CPSC490 176a886               | @TylerWard741          | #114 | Nov 25            |
| #120 File #37/#38 child tasks, link §4                    | @TylerWard741          | #121 | Nov 26            |
| #122 Write §3/§4 prose from specs/design/implementation   | @TamtungOS             | #130 | Nov 30            |
| #101 check_repo_clean.py wrapper                           | @Mathieu2303           | #131 | Nov 30            |
| #18 Write §5 Project Outcomes and §6 Timeline              | @ready2pullallnighters | #132 | Nov 30            |
| #59, #115 Four-label wording sync, header fix, §4 links    | @TylerWard741          | #133 | Nov 30            |
| #98 Sprint 3 review facts corrected to Nov 16 boundary     | @TylerWard741          | #124 | Dec 2             |
| #129 File #122, move #18 to Sprint 4                       | @TylerWard741          | #123 | Dec 2             |
| #98 Release Sprint 2 + Sprint 3 to `main`                  | @TylerWard741          | #110 | Dec 3             |

## Open at the boundary (Dec 7 snapshot)

| PR   | Story/task                                              | Owner        | Status                                                                                   |
| ---- | --------------------------------------------------------- | ------------ | ------------------------------------------------------------------------------------------ |
| #134 | #37/#117/#118 Dashboard alerts, mileage window             | @emilyvlsco  | Review requested (Tyler, Ethan); zero reviews submitted as of this snapshot                |
| #128 | Part of #119/#38 Five-scenario end-to-end validation       | @TylerWard741 | Mathieu/Ethan's Dec 2-3 approvals were dismissed by a new commit (Dec 7 night) scoping it to scenarios 2-4 against the live endpoint; needs fresh review |

## Merged shortly after the boundary

| Story/task | Owner | PR | Merged (UTC) |
| --- | --- | --- | --- |
| #135 Move epic/story citations to §2, link #106, drop template line | @TylerWard741 | #136 | Dec 8, 03:08 |

## Carried over, and why

| Story                                      | Owner                   | Status at this snapshot                                                                                            | Decision                 |
| ------------------------------------------- | ------------------------ | --------------------------------------------------------------------------------------------------------------------- | ------------------------- |
| #13 Development plan                       | @TylerWard741           | Not started; carried a fourth time                                                                                     | decision pending (Tyler) |
| #31 Objective 1.3: entry/import interface   | @emilyvlsco             | All 7 acceptance criteria checked per sprint-3.md's test evidence; issue still open                                    | decision pending (Tyler) |
| #32 Objective 1.4: dashboard                 | @ready2pullallnighters  | 8 of 9 criteria checked; criterion 7 (nickname editing) still open as #125, unassigned `sp:`                          | decision pending (Tyler) |
| #34 Objective 2.1: recommendation engine     | @TylerWard741           | All 4 criteria checked per sprint-3.md's test evidence; issue still open                                               | decision pending (Tyler) |
| #36 Objective 2.3: four status labels        | @Mathieu2303            | Wording synced (#133); code (label_rule.py) merged in Sprint 3; issue still open                                       | decision pending (Tyler) |
| #37 Objective 2.4: dashboard alerts          | @emilyvlsco             | Blocked on PR #134 (open, unreviewed)                                                                                  | blocked on PR #134       |
| #38 Objective 2.5: five-scenario validation  | @TylerWard741           | Blocked on PR #128 (open, held pending real-endpoint extension)                                                        | blocked on PR #128       |
| #125 Nickname editing (criterion 7 of #32)   | @ready2pullallnighters  | Has a real `## Parent: #32` in its body (verified via `gh`), so no `sp:` is correct — points already roll up into #32. No PR opened yet | decision pending (Tyler) |

## Loop health (docs/aidlc/loop-engineering.md §8)

|                                               | This sprint      |
| --------------------------------------------- | ---------------- |
| Iterations to green, average per PR           | not yet computed |
| Harness rules added (rows in the harness log) | 0                |

## Prototype increment

_pending — Tyler to describe in his own words._

## Feedback we received, and what we did about it

_pending — Tyler to fill in from the instructor's Dec 3 readiness sweep and any other feedback this sprint._

## Contribution snapshot (Nov 17 – Dec 7, real Sprint 4 work only; excludes Sprint 3's own Nov 17 crunch overflow already counted in sprint-3.md)

| Member                 | Merged PRs                          | Issues closed                          | Reviews given (on this sprint's PRs) |
| ---------------------- | ------------------------------------ | ---------------------------------------- | ------------------------------------- |
| @TylerWard741          | 7 (#113, #114, #121, #133, #124, #123, #110) | 6 (#111, #112, #120, #59, #115, #129) | 3                                      |
| @TamtungOS             | 1 (#130)                             | 1 (#122)                                  | 11                                     |
| @Mathieu2303           | 1 (#131)                             | 1 (#101)                                  | 4                                      |
| @ready2pullallnighters | 1 (#132)                             | 1 (#18)                                   | 5 (plus 1 from `toodols`, same account-hygiene note as before) |
| @emilyvlsco            | 0 (PR #134 open, not yet merged)     | 0                                         | 1                                      |

Reviews counted are submitted reviews (approve, request changes, or
comment), including ones later dismissed, same convention as sprint-3.md.

## What we change next sprint

_pending — Tyler to fill in (this carries into CPSC 491, not another Sprint 4-style boundary)._
