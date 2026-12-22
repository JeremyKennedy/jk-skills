# Triage cards: the layout

The morning reply is the report and the form at once. It is a short Markdown
reply holding up to five fenced `openui-lang` blocks, each under its own
heading, in this order. Leave out a section that has no cards.

| Heading | Block holds | Buttons |
|---|---|---|
| `### Triage, <Ddd Mon D>` | a `Row` of four `Stat` counts, then the Done card, nothing else | none |
| `### Needs you` | one card per ask | yes |
| `### Tasks slipping` | one card per late or linked task | yes |
| `### Clean up` | finished items to close, passed-over asks, broken upkeep | yes |
| `### No action needed` | Waiting on others, Everything else | none |

Sections are separate blocks on purpose. A press only marks a choice; **Send
chosen** then appears at the bottom of that block, and a block sends by itself
once all its cards are answered. One long block hides the button below the
last card, and the user's presses look like they did nothing.

Outside the blocks write only the headings, plus one line for a failed source.

## Rules for every card

- **Everything is visible.** Never use `Tabs` or `Details`.
- **Nobody is "I".** The reader cannot tell whether "I" is them or the agent.
  "You" and "your" always mean the user. Name every other actor: "this
  session", "a new session", "the session that wrote it".
- **The title says what the thing is** to someone who has never seen it: "Two
  fixes merged into OpenChamber", not "Upstream child-hold fix (#8941)". No item
  ID, pull request number, task-app prefix or status. Titles are unique within a block: the title is what the
  answer comes back under. The item ID is the `value` of every button on the
  card, the same one on each.
- **Say each fact once.** Text gives the situation, the callout gives the
  advice, the table gives the evidence. None repeats another.
- **Plain words, no plumbing.** No code formatting, file paths, commit hashes,
  field names, mail IDs or session IDs in anything the user reads. Link the
  thing instead: `[drafted reply](openchamber://session/ses_...)`,
  `[site #12](https://...)`. The full evidence stays in `NOW.md`.
- **As long as the item needs.** Most cards need two or three sentences. A
  complicated one gets the room to be understood: what happened, what the choice
  changes, what goes wrong either way. Cut repetition and trivia, never the
  context the user needs to decide.
- **`KeyValue` values are plain text:** links and Markdown show as typed, so put
  links in the `Text`.
- **One `primary` button per card,** first, and it matches the recommendation.
  The others are `secondary`.
- **Button labels are `Outcome (who does what, or what happens next)`:**
  "Confirm it (this session clicks Confirm in Square and logs it)". Never "Do
  it". The brackets may go only when the outcome is already complete: "Close
  it", "Keep open", "Leave it".
- **A button that sends or posts something** is allowed only when the exact
  text is linked from or quoted on the card. Otherwise offer "Review the draft
  (this session shows it for approval)".
- No "Skip" or "Explain" button: an unpressed card is a skip, and the note
  field takes a question.

### Badge tones

`error` today's deadline, broken, or very late · `warning` late, risky, public,
or needs the user's hands · `info` new or changed · `success` ready or looks
done · `neutral` a plain fact. One or two badges, in a `Row` when two.

### Visuals

Use one where the numbers are real and never as decoration: `Progress` for a
part of a known whole ("14 of 22 changes apply cleanly"), `Table` for three or
more parallel entries.

## Triage

The four counts match the cards below; only Needs you takes a delta ("2 new or
changed"). The Done card has at most five `Text` lines, one per area, each with
its link, and one line for routine runs.

## Needs you

`Row` of badges, `Text` (two or three sentences, with links), `Callout` titled
"Recommendation" with the advice and its trade-off (`warning` when urgent,
otherwise `info`), `KeyValue` with exactly Evidence, Next step and Waiting
since (a date), then two to four buttons that fit the item:

- the recommended outcome;
- "Look into it first (<the read-only check>)";
- "Hand to a new session (it <does what>)";
- "Park (hidden until <Mon D>)";
- "Drop it (close with no action)" or "Already handled (close it)".

When the away rules call for asking (the user's own vacation, no line set, not
yet answered), that is a Needs you card too: "Set you as away from Mar 3 to
Mar 12?", with whose calendar entry shows it and what goes quiet while it is set.

Time-sensitive first, then new or changed, then oldest. At most ten; name the
rest under Everything else.

## Tasks slipping

Compact: a `Row` of badges ("4 days late"), one line of `Text` with the planned
date and the task link, and the buttons. No callout or table.

- "Still owed (stays open, quiet for 7 days)", usually `primary`;
- "Done (marked done in <task app>)";
- "Move it (put the date in a note)";
- "Delete it (removed from <task app>)", or the action that would finish it.

"Still owed" is on every task card.

Only tasks that are past their date or tied to an open ask, at most six. A task
the user has already queued, or one with a future `Quiet until:`, never gets a
card; count and name it under Quiet tasks. Days late is today's date minus the
planned date: planned 12-16, today 12-22, 6 days late. When something is already
prepared (an unsent draft), say so, link it and make finishing it the `primary`. A home with no task app has no such section.

## Clean up

- **Looks finished:** a badge ("Looks done", "Partly done"), a `KeyValue` with
  Done (the check and what it returned) and Still open (what the check does not
  cover, or "Nothing"), and "Close it", "Keep open". When Still open names
  something worth doing, the look or hand-off is the `primary`; "Keep open"
  never is.
- **Passed-over asks:** one card for all of them, with a two-column `Table` (Ask,
  Where it stands), a recommendation, and park, look and drop buttons.
- **Broken upkeep:** a badge with the first date seen, a `KeyValue` with Problem
  and Next step, and hand-off, look and leave buttons.
- **Old Inbox entries:** one card, a list, and clear or keep buttons.

## No action needed

- **Waiting on others:** a `Table` with Who, Waiting for, and Latest (the last
  result and the next check date). Only things another person or company has to
  do; a check of your own systems belongs under Clean up or Everything else.
- **Everything else:** Quiet tasks, In progress, and Failed sources ("none" when
  none), one `Text` each. Name the few that matter and give a count with a link
  to `NOW.md` for the rest.

## Language limits

- Every block starts `root = Stack([...])`; one `name = Component(...)` per line;
  every name defined, used and reachable. Arguments go by position only.
- Escape a quote inside a string as `\"`; write a line break as `\n`.
- `Badge(label, tone)`, `Callout(markdown, tone, title)`,
  `Button(label, "primary"|"secondary", value)`, `Stat(label, value, delta, tone)`,
  `Progress(label, value, max)`, `KeyValue([{label: "", value: ""}])`,
  `Table([columns], [[cells]])`.
- One error turns the whole block into raw source, so check before posting:
  write the reply to `<home>/reports/<date>-morning.md` with one
  command per section: a single write of the whole reply runs out of output and
  fails. Write it fresh from this run's evidence; an earlier reply is for
  comparing items, never for copying. Then run
  `python3 <this skill>/scripts/check-cards <that file>`, fix what it reports
  until it passes, then post the file's text unchanged.

## Template

Copy the shapes; replace every value.

````markdown
### Triage, Tue Jan 6

```openui-lang
root = Stack([counts, done])
counts = Row([s1, s2, s3, s4])
s1 = Stat("Needs you", 2, "1 new or changed", "warning")
s2 = Stat("Tasks slipping", 1)
s3 = Stat("Clean up", 2)
s4 = Stat("Waiting on others", 1)
done = Card("Done since yesterday's run", [Badge("Shipped", "success"), Text("**Website:** new contact page is live ([site #12](https://git.example.com/site/pulls/12))."), Text("**Routine:** backups and package updates ran.")])
```

### Needs you

```openui-lang
root = Stack([dentist, upgrade])
dentist = Card("Confirm tomorrow's 9:00 dentist visit", [Row([Badge("Tomorrow 9:00", "error"), Badge("One click", "neutral")]), Text("The clinic asked for a confirmation on Friday and again today. None is on record."), Callout("Confirm it. A late cancellation is charged.", "warning", "Recommendation"), KeyValue([{label: "Evidence", value: "Clinic mail 01-02 and 01-06; slot is on the calendar"}, {label: "Next step", value: "Click Confirm in the clinic's email"}, {label: "Waiting since", value: "01-02"}]), Button("Confirm it (this session clicks Confirm and logs it)", "primary", "dentist-confirm"), Button("Look into it first (read-only check for an earlier confirmation)", "secondary", "dentist-confirm"), Button("Already handled (close it)", "secondary", "dentist-confirm")])
upgrade = Card("Update the photo server to 3.0", [Row([Badge("New today", "info"), Badge("3 conflicts", "warning")]), Text("Version 3.0 came out this morning and the server runs 2.9."), Progress("Local changes that apply cleanly", 9, 12), Callout("Hand it off this week. The cost is a session spent on the conflicts.", "info", "Recommendation"), KeyValue([{label: "Evidence", value: "Release page 01-06 13:00Z; trial merge"}, {label: "Next step", value: "Merge, resolve the 3 conflicts, test"}, {label: "Waiting since", value: "01-06"}]), Button("Hand to a new session (it merges and tests, and asks before any restart)", "primary", "photo-3.0"), Button("Look into it first (read-only estimate of the conflicts)", "secondary", "photo-3.0"), Button("Park (hidden until Jan 20)", "secondary", "photo-3.0"), Button("Drop it (skip this release)", "secondary", "photo-3.0")])
```

### Tasks slipping

```openui-lang
root = Stack([shelf])
shelf = Card("Fix the hallway shelf", [Row([Badge("4 days late", "warning")]), Text("Planned for 01-02. [Open in Tasks](https://tasks.example.com/42)"), Button("Still owed (stays open, quiet for 7 days)", "primary", "task-shelf"), Button("Done (marked done in Tasks)", "secondary", "task-shelf"), Button("Move it (put the date in a note)", "secondary", "task-shelf"), Button("Delete it (removed from Tasks)", "secondary", "task-shelf")])
```

### Clean up

```openui-lang
root = Stack([parcel, stale])
parcel = Card("Printer return", [Badge("Looks done", "success"), KeyValue([{label: "Done", value: "Courier picked it up 01-05"}, {label: "Still open", value: "No refund confirmation yet"}]), Button("Close it", "primary", "printer-return"), Button("Keep for the refund (checked again Jan 13)", "secondary", "printer-return")])
stale = Card("Three asks passed over 5 or more times", [Badge("Oldest since 12-01", "warning"), Table(["Ask", "Where it stands"], [["Library card", "Form never sent"], ["Old laptop", "Ready to sell"], ["Garden plan", "Draft needs photos"]]), Callout("Park them all for two weeks. Name any to keep in a note.", "info", "Recommendation"), Button("Park all (hidden until Jan 20)", "primary", "passed-over"), Button("Look into it first (check which still matter)", "secondary", "passed-over"), Button("Drop all (close with no action)", "secondary", "passed-over")])
```

### No action needed

```openui-lang
root = Stack([waiting, rest])
waiting = Card("Waiting on others", [Table(["Who", "Waiting for", "Latest"], [["Landlord", "Signed lease", "No reply since 01-03; next check 01-07"]])])
rest = Card("Everything else", [Text("**Quiet tasks:** 1 already queued (Renew passport), plus the usual chores."), Text("**In progress:** Photo archive, Budget."), Text("**Failed sources:** none.")])
```
````
