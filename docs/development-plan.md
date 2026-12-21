# Development plan — Group 09 — Sigma Squad

> Due with the proposal. Revisit it at **every sprint review** and change what
> is not working — a plan nobody revises is a plan nobody uses.

## 1. Team charter

### External goals

The team wants genuine practice with the professional workflow — git
branches, pull requests, code review, sprints, and issue tracking — as
habits that carry past this course, not just a grade.

### Attendance

| | Our rule |
|---|---|
| Expected meetings | Tuesday class time (7:00-9:45 PM), plus Discord as needed between classes |
| Acceptable excuse | Illness, work shift, family — told in the group chat before the meeting |
| Unacceptable | Silent no-show |
| In an emergency | Tell Tyler (team lead) first; he relays to the rest of the team and the work gets reassigned or covered |

### Accountability — with numbers

**Write a quantified trigger and a real consequence for each row.** A vague
charter ("we will all do our share") is useless at the moment you need it.
The point of numbers is that nobody has to muster the courage to accuse a
teammate — they point at the rule everyone already agreed to.

| Concern | Trigger (measurable) | Consequence |
|---|---|---|
| Missing meetings | Misses 20% of team meetings in a sprint | Brings coffee; second occurrence → the team raises it at the project meeting |
| Not contributing code/docs | Fewer than 5% of the team's merged PRs by the sprint boundary | Meeting with the instructor |
| Work quality | A PR reopened twice for the same missed acceptance criterion | Pairs with a teammate on the next story |
| Not reviewing | Reviews no PR in a sprint | Takes the reviewer rotation for the next sprint |
| Going dark | No response in the group chat for 3 days | Team lead calls; then the instructor is told |

### Quality assurance

In practice, Tyler was the de facto QA/harness owner every sprint — running
the harness, fixing CI, and keeping the board and proposal in sync. This
was never formally rotated; recorded here as the real practice rather than
an aspirational rotation that didn't happen.

| Sprint | QA / harness owner |
|---|---|
| 1 | Tyler |
| 2 | Tyler |
| 3 | Tyler |
| 4 | Tyler |

### Decision making

Majority vote. If the team disagrees, we vote and the majority's choice
wins; Tyler, as team lead, breaks ties and calls the decision if it has
stayed open more than a day or two.

## 2. Workflow

- Branching, PRs, review and CI: [`git-workflow.md`](git-workflow.md).
- Issues, labels, sprints and the board: setup guide §4.
- **Working agreements we set for ourselves** (recommended defaults, not
  course requirements — see setup guide §8): every member
  makes at least **2 merged contributions per sprint**; pull requests stay
  under **10 files / 500 lines** except by agreement; and we treat
  **unmerged work as unfinished** — if it is not merged by the sprint
  boundary it carries over.

## 3. Use of AI and LLMs

The team uses AI assistants (mainly Claude Code) across the proposal, the
documents, and the prototype, under one rule that has held all semester:
AI never writes the submitted proposal or report prose — only a team
member's own words go into graded sections. AI may draft code, tests,
documentation, commit messages, and PR descriptions, which the author reads,
tests, and can explain before merging.

The course rules are in [`aidlc/hitl-gates.md`](aidlc/hitl-gates.md); the
prompts are in [`aidlc/prompt-library.md`](aidlc/prompt-library.md). Every
deliverable carries a disclosure, and every PR says what was verified.

Our own addition, beyond the course minimum: under deadline pressure, AI has
sometimes drafted plain factual sentences built from facts a team member
picked via multiple choice (used for sprint-review prose) rather than that
member freely dictating the wording. Every such instance is flagged inline
in the document itself, and the team member is expected to re-read and
reword it in their own voice before final submission.

## 4. Risk register

Review and update at every sprint boundary. Likelihood and impact: H / M / L.

| # | Risk | L | I | Early warning sign | What we will do about it | Owner |
|---|---|---|---|---|---|---|
| R1 | Work piles up in the final 48 hours of a sprint instead of spreading out | H | M | Cards still in Backlog/To-Do with 3 days left in the sprint | Tyler nudges the team by mid-sprint instead of the last days; split large tasks earlier | Tyler |
| R2 | A teammate's assigned writing/revision task sits untouched close to a hard deadline | M | H | Zero commits or branches for an assigned task with less than a week left | Tyler checks in directly, not just over Discord, and reassigns to someone with bandwidth if needed | Tyler |
| R3 | A member drops the course or becomes unavailable | L | H | Missed meetings, per the attendance triggers above | Re-scope to the objectives still achievable; tell the instructor early | Tyler |
| R4 | Two open PRs both edit the same point in proposal.md's section 4, causing a merge conflict | H | L | Two open PRs both touching section 4 at once | Resolve by keeping both sides' content; this is expected given how often the team edits that section, not a sign anything's wrong | Whoever merges second |

〈Risks whose early warning sign has already appeared are not risks any more —
they are problems. Move them to an issue.〉

## 5. Technology and environment

React + TypeScript + Tailwind on the frontend, Python Flask on the backend,
SQLite for the prototype's database, GitHub Actions for CI, and pandoc +
LibreOffice for the Word export pipeline. No sponsor or third-party API
accounts are needed for V1; every member has GitHub write access to the
repository. The detail and reasoning behind each choice is in the
proposal §3/§4.
