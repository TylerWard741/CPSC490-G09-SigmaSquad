# Sprint 4 review — Nov 17 – Dec 7

> **Snapshot taken Dec 7, night of the sprint boundary, by Claude at Tyler's
> request, then updated several times overnight as PRs merged and issues
> closed in real time.** Fact tables below are pulled directly from `gh`
> against the live repo. #136, #134, and #140 all merged during that same
> overnight update window (Dec 8, 03:08-06:23 UTC) and are folded directly
> into "Completed" and "Closed by hand" below under one rule: anything
> merged while this document was still being actively updated that same
> night counts as part of the live snapshot, regardless of exact minute
> relative to the Dec 7 boundary. Three of the four prose sections
> (Prototype increment, Feedback we received, What we change next sprint)
> were filled in on Dec 19-20 using a multiple-choice shortcut under
> deadline pressure rather than free dictation — see each section's own
> note. **Prototype moved** is Tyler's own words, dictated Dec 20.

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

**Prototype moved:** With the current prototype, users can view upcoming service recommendations on the dashboard, they can see status labels/alerts tied to those service recommendations, they can choose from more vehicles, and they can test five different scenarios.

## Velocity

|                                                                                    | Story points | Stories |
| ---------------------------------------------------------------------------------- | ------------- | ------- |
| Planned (every issue carrying the Sprint 4 milestone, inferred from `sp:` labels; recomputed live Dec 7 night, correcting an earlier miscount that missed #126) | 48 | 21 |
| Completed (closed as of this final Dec 7 night snapshot) | 33 | 16 |
| Open at this snapshot (#13, #32, #36, #38, #137; `sp:`-bearing issues only) | 15 | 5 |

16 completed + 5 open = 21 planned. Child tasks under a story (#91, #117,
#118, #119) and #125, which has a parent (#32) so correctly carries no
`sp:` of its own, are real Sprint 4 work but carry no points, so they're
excluded from this table by design, not dropped by mistake. #137 (this
very task) is counted as open here even though it's nearly done, since
its own PR hasn't merged yet.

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
| #135 Move epic/story citations to §2, link #106, drop template line | @TylerWard741 | #136 | Dec 8 (03:08)     |
| #117, #118, #37 Dashboard alerts list, mileage window      | @emilyvlsco            | #134 | Dec 8 (04:34)     |
| #139 Expand vehicle catalog (RAV4, Highlander, Tacoma)     | @ready2pullallnighters | #140 | Dec 8 (06:23)     |

## Open at the boundary (Dec 7 snapshot)

| PR   | Story/task                                              | Owner        | Status                                                                                   |
| ---- | --------------------------------------------------------- | ------------ | ------------------------------------------------------------------------------------------ |
| #128 | Part of #119/#38 Five-scenario end-to-end validation       | @TylerWard741 | Mathieu/Ethan's Dec 2-3 approvals were dismissed by a new commit (Dec 7 night) scoping it to scenarios 2-4 against the live endpoint; needs fresh review |
| #142 | #125 Add vehicle nickname editing to the dashboard         | @TylerWard741 | Reviewers requested (Ethan, Mathieu); opened Dec 7 night, not yet reviewed |

## Closed by hand, Dec 7 night

#31 and #34 were fully built and merged during Sprint 3 itself; only the
issue close was missing, caught and fixed tonight. #37 is genuine Sprint 4
work that finished tonight (PR #134).

| Story | Owner | Evidence | Closed |
| --- | --- | --- | --- |
| #31 Objective 1.3: entry/import interface | @emilyvlsco | All 7 criteria checked live on GitHub; built by #85/#86/#87, merged via PR #88/#94/#97 in Sprint 3 | Dec 7 |
| #34 Objective 2.1: recommendation engine | @TylerWard741 | All 4 criteria checked live on GitHub; built by #72/#73/#74, merged via PR #93/#95/#96 in Sprint 3, windows landed via #104 | Dec 7 |
| #37 Objective 2.4: dashboard alerts | @emilyvlsco | All 5 criteria checked live on GitHub; built by #117/#118, merged via PR #134 (approved Mathieu, merged by Emily) | Dec 8 |

## Carried over, and why

| Story                                      | Owner                   | Status at this snapshot                                                                                            | Decision                 |
| ------------------------------------------- | ------------------------ | --------------------------------------------------------------------------------------------------------------------- | ------------------------- |
| #13 Development plan                       | @TylerWard741           | Not started; carried a fourth time                                                                                     | decision pending (Tyler) |
| #32 Objective 1.4: dashboard                 | @ready2pullallnighters  | 8 of 9 criteria checked; criterion 7 (nickname editing) now has an open PR (#142), reassigned from Ethan to Tyler who built it tonight | decision pending (Tyler) |
| #36 Objective 2.3: four status labels        | @Mathieu2303            | Wording synced (#133); code (label_rule.py) merged in Sprint 3; issue still open                                       | decision pending (Tyler) |
| #38 Objective 2.5: five-scenario validation  | @TylerWard741           | Blocked on PR #128 (open, held pending real-endpoint extension)                                                        | blocked on PR #128       |
| #125 Nickname editing (criterion 7 of #32)   | @TylerWard741           | Has a real `## Parent: #32` in its body, so no `sp:` is correct — points roll up into #32. Reassigned from Ethan to Tyler Dec 7 night; PR #142 open | blocked on PR #142       |

## Loop health (docs/aidlc/loop-engineering.md §8)

|                                               | This sprint      |
| --------------------------------------------- | ---------------- |
| Iterations to green, average per PR           | not yet computed |
| Harness rules added (rows in the harness log) | 0                |

## Prototype increment

> **Note:** these are Tyler's own facts, picked from a multiple-choice prompt
> under deadline pressure (Dec 19) rather than free-dictated — re-read before
> the final submission and reword in your own voice if anything reads wrong.

The dashboard now shows status labels (Due Soon, Due Now, Overdue) with each
service's mileage window and miles remaining or past due (#117, #118, #37).
The vehicle catalog was expanded with the RAV4, Highlander, and Tacoma, each
with sourced interval data, on top of the existing Camry, Corolla, and Civic
(#139). A five-scenario end-to-end test suite now validates the
recommendation engine against real API calls (#119, #38). Vehicle nickname
editing (#125) did not ship within this sprint — PR #142 was still open at
the Dec 7 boundary and was later closed in favor of a fresh rebuild, which
shipped via PR #165 on Dec 19, after this sprint's boundary — so it is not
counted as part of this sprint's increment.

## Feedback we received, and what we did about it

> **Note:** same caveat as above — picked from multiple choice, reword if needed.

The instructor's Preview-paper feedback came back and the team filed nine
revision tasks from it (#146-#154, tracked for linking by #155): rewriting
the Abstract and Problem Statements, adding cited evidence, redrawing
Figures 3-5, writing the remaining section 4 specs, fixing section 6, and
sharpening Related Work and section 7's authorship statement. Most of these
were still being worked through as this document was written.

## Contribution snapshot (Nov 17 – Dec 7, real Sprint 4 work only; excludes Sprint 3's own Nov 17 crunch overflow already counted in sprint-3.md)

| Member                 | Merged PRs                          | Issues closed                          | Reviews given (on this sprint's PRs) |
| ---------------------- | ------------------------------------ | ---------------------------------------- | ------------------------------------- |
| @TylerWard741          | 8 (#113, #114, #121, #133, #124, #123, #110, #136) | 7 (#111, #112, #120, #59, #115, #129, #135) | 3                                      |
| @TamtungOS             | 1 (#130)                             | 1 (#122)                                  | 11                                     |
| @Mathieu2303           | 1 (#131)                             | 1 (#101)                                  | 4                                      |
| @ready2pullallnighters | 2 (#132, #140)                       | 2 (#18, #139)                             | 5 (plus 1 from `toodols`, same account-hygiene note as before) |
| @emilyvlsco            | 1 (#134)                             | 3 (#37, #117, #118)                       | 1                                      |

Reviews counted are submitted reviews (approve, request changes, or
comment), including ones later dismissed, same convention as sprint-3.md.
"Issues closed" counts the exact `Closes #N` issues named in that
person's own merged PR bodies, the same rule this table already used —
it does not include #31/#34 (fully built in Sprint 3, only the hand
close happened tonight) or #142 (not yet merged).

## What we change next sprint

> **Note:** same caveat as above — picked from multiple choice, reword if needed.

Work needs to spread across the sprint instead of landing in the final 48
hours. That pattern has repeated every sprint this semester (Sprint 2,
Sprint 3, and again here), and it's the direct cause of the recurring
Transparency-lens deduction, since late work also means card status jumps
straight to Done with no time in In Progress or In Review. Starting earlier
in CPSC 491 — targeting a merged PR by the sprint's midpoint instead of the
last two days — should fix both at once.
