# Morning run: report, form and housekeeping

The skill's "Morning run" section is the procedure; this file holds the rules
it points to. These rules are shared across every coordination home and win
over a home README wherever they overlap. The home README still owns that
home's report shape, length, sources and extra steps.

## Unattended rules

A scheduled run has nobody watching. Until the user answers its card block:

- it never starts, messages or steers another session, and never uploads,
  posts, comments or writes anything outside the coordination home;
- it never asks through the question tool, which would stall the run; it asks
  once, with the card block in its reply, at the end;
- it reads secrets only from the files the home's `collector.json` and README
  name, never by guessing paths;
- it never restarts timers, services or agents, including its own.

The wrapper that starts the run archives the home's earlier triage sessions
(except one that is busy) before it starts, so the run itself archives nothing.

## The report

- The chat report is one fenced `openui-lang` block in the reply; it is also
  the form (see "The card block"). The archived
  `<home>/reports/<date>-morning.md` keeps the full written record for the next
  run's diff; do not paste a second prose report around the block.
- Lead with the summary card's new / changed / resolved / unchanged counts,
  then the legend card and the `Done since last read` card, then follow the
  home README's sections.
- Each card carries its own context: the plain action, its age, the evidence,
  the raise result, the recommendation and the next step. Never repeat a
  card's detail in another card or in chat text.
- When the block is the form, leave authorization phrases out of the chat;
  they stay in `NOW.md`. Without a block, each line ends with its phrase.
- Every open item appears somewhere: in full, in a collapsed line, or named in
  the remainder.
- Task-app picks are judgment, not a score dump: start from the score order,
  skip a routine chore with no clock today and name it in the skipped line,
  promote a dated or open-item-linked task and say why. Never promote a task
  under a quiet date (`Quiet until: YYYY-MM-DD`). `queued` signals intent, not
  that a task is due today: check its do date against the day. Dedupe against
  open items: one task, one card, never a second ask.
- A broken source or cleanup flag already in `BACKLOG.md` gets one line
  ("known: BACKLOG #n"), never the full repeat.

### Proposed closed, waiting and unchecked lines

These lines must say why, not just that a check happened. "Verified again;
last touch today" is not a reason.

- **Proposed closed:** (a) the exact check and the value it returned that says
  the item is done ("`GET /api/config` returned 2026.12.2"; "sent mail 12-15
  10:02 to the gas company with the meter photo"); (b) what that check does not
  cover, so what would still be open if the user keeps it ("does not show the
  reply arrived"; "checks the deploy, not that the page renders"); (c) the
  reply that closes it, or its card row.
- **Waiting on / unchecked:** what is missing (the event, reply or access not
  yet seen), the check that would clear it and when it runs next, and for an
  unchecked item what was tried and why it failed.
- One line each still, using the compact form "done: <check → value>; not
  covered: <gap>; close: <reply>". Names alone, or "verified", never stand in
  for the check.

### Tuning offers

A tuning offer proposes something the block does not already ask. Before
offering one, check the ask list and the current state: never offer an away
line when one is set, when the user just said they are back, or when a card
already asks it; never offer to park or reschedule an item that has its own
card. When the offer and an ask overlap, keep the ask and drop the offer.

## Stable items and repeats

- Each item keeps its ID and title from the run that created it. Update the
  status, raise result and next steps; reword the title only when the work
  itself changed, and then say so in the diff. The ID is what the diff, the
  counter and the card all key on.
- `Shown: N since MM-DD` counts the runs that listed the item as an ask. It
  restarts when the user answers it or the item materially changes.
- At `Shown` 5 or more with no response, the item leaves the full ask list and
  joins one collapsed line: "Unchanged, no response: <title> (since MM-DD),
  ...". It stays ranked in `NOW.md`, and the group card offers park or close on
  the whole group. It is never parked or closed without that answer.

### Task quiet dates

- "I know — still owed" records `Quiet until: YYYY-MM-DD` on the task in
  `NOW.md` (default today + 7 days; a note may give another date). It leaves
  the task-app entry untouched, never PATCHes ScoreDo. While the quiet date is
  in the future, the task is never promoted, never gets a card and never counts
  as an ask; it appears only in one quiet count line. After the date it may be
  promoted again by the normal rules.
- Quieting applies only to task-app rows, never to asks, closures or groups.

## Old Inbox entries

An Inbox entry (an FYI) older than ten working days joins the old-Inbox group
card, one line per entry. The group card offers "Clear it now (move to the home
log)" and "Keep in Inbox"; a note may clear or keep individual entries. Cleared
entries move to the home's log.

## Failing sources and repeated cleanup

A source failure or cleanup flag seen in three runs in a row gets one
`BACKLOG.md` entry: the first date, the evidence and a proposed fix. From then
on the report shows the one-line reference, and its card offers "Hand to a
session" and "Look into this first (read-only check of …)".

## Away mode

- `Away until: YYYY-MM-DD` near the top of `NOW.md` marks the user as away.
  The user sets it in plain words ("on vacation until Jan 4", in a reply or a
  card note), or by answering yes when the run sees a trip or vacation on the
  calendar with no line set and asks once. "I'm back" clears it; it expires
  after its date.
- While away, the report leads with what moved (Done, new and changed items),
  then deadlines within 48 hours, outages and trip items. Everything else is
  one count, and the block covers only those items.
- When the README names sibling homes, the run writing the line copies it to
  their `NOW.md`. A home whose README says it skips while away is not run: its
  wrapper reads the line and exits before starting a session.

## The card block (the form)

Open the run's one form as a fenced `openui-lang` block in the reply, never a
`Choice` grid and never the question tool. One `Card` per decision, one
`Button` per option, `value` = the item ID. Each card whose title is unique is
one decision; presses only choose, and the answers reach the session together
when every card has one or the user presses **Send chosen**. This holds for an
unattended run too: the block settles in the run's final reply, and the answer
starts the next turn in the same session.

- **First card (summary):** counts and one line of state.
- **Second card (legend):** title "What the buttons do", with a first line:
  "Pick any cards — you can skip cards — add notes where useful, then press
  **Send chosen** at the bottom; nothing is sent until you do." Then one
  `KeyValue` line per button kind saying exactly what happens after the click.
- **Third card (Done since last read):** shipped, merged, deployed or decided
  since the last read with dates and links, one line per area; recurring
  background runs collapsed.
- **One card per ask, task, tuning offer, closure proposal and group.** In this
  order: `Badge` for the state ("today · ready", "new 12-22 · ready",
  "changed 12-22 · ready", "promoted · open", "proposed closed", "tuning",
  "collapsed", "known BACKLOG"); `Text` with the brief and evidence; `Callout`
  with the recommendation and its trade-off (`warning` when urgent, `info`
  otherwise); `KeyValue` with Evidence, Raise when and Next step (plus Task
  link on task cards); then the outcome `Button`s.
- **Every button label names its outcome**, never a bare "Do it": "I'll send
  it now (I send the draft from the mailbox and log it)", "Confirm for me now (I click
  Confirm in Square and log it)", "Mark done in ScoreDo (I set it done and
  log)", "Close it now (rewrite STATUS/log, commit, push)", "Clear it now
  (move to the home log)". The `primary` button is the recommended option, one
  per card; the rest are `secondary`.
- **Ask cards:** the recommended concrete outcome first, then the ones that fit
  — "Look into this first (read-only check of …)", "Hand to a session (…)",
  "Park 2 weeks" (or the stated period), "Skip for now", "Mark handled (close
  with evidence)", "Explain". Do not pad every card with every button. For an
  approval that belongs to an existing session, name it in the label ("Approve
  and post now (I task ses_… to post issue + PR)").
- **"Look into this first"** starts a read-only investigation with the card's
  exact question and reports back before anything is changed or sent.
  **"Hand to a session"** starts a Build session with the card's next steps as
  the brief (only when the answer arrives, never during the unattended run).
- **Task-app cards:** "I know — still owed (quiet 7 days)" (primary when that
  is the recommendation), "Mark done in ScoreDo (I set it done and log)",
  "Move do date (use the date in your note)", "Skip this week", "Leave as is
  (no ScoreDo change)". Never label a task button "Do it".
- **Proposed closures:** "Close it now (rewrite STATUS/log, commit, push)",
  "Look into this first (…)", "Hand to a session (…)", "Keep open". The card
  still states done, not covered and last touch.
- **Groups:** one card per group (collapsed repeats, old Inbox entries,
  BACKLOG fixes). List each entry with its one-line evidence; the card offers
  group buttons, and a note may name individual entries to clear, keep or
  close.
- **Waiting and remainder:** plain cards with no buttons, after the decision
  cards.
- Keep the block to the report's items: one card per item, never a second ask
  for the same item; put routine repeats and quiet tasks in their count line,
  not in cards.
- **Rating bounds are hard limits of the UI parser:** if a `Choice` field is
  used anywhere in the block, `score` is an integer 1 to 10, `risk` 1 to 5,
  `value` 1 to 5, on every option of every `Choice`. One value outside its
  range (a `value: 8`, as on 12-16) makes the parser reject every `Choice`, and
  the user sees raw source instead of a form. Check every option against these
  bounds before calling the tool.

After the block is posted, send one notification where the harness offers one:
"Triage: <N> new, <M> urgent; cards waiting — press Send chosen." Then end the
run.

## Applying the answer

- Card answers arrive together, each with its button and/or its note. A card
  sent with no choice is not a decision: leave it ranked and unchanged, and
  list it again on the next run. A note without a choice is an instruction:
  follow it ("this is spam" clears the entry as spam), or ask on a small
  follow-up block when it is unclear.
- **Moderately prefer subagents for actioning.** When an answer names work to
  do — a bounded action, check, draft or read-only investigation — dispatch it
  to a subagent (see Dispatch) with full context and a narrow write scope,
  rather than doing it inline and filling the main thread with its output. Only
  recording the decision in `NOW.md`/STATUS/log and writing the reply stay in
  the main thread.
- **First-person outcome buttons** ("I'll … now", "Confirm for me now", "Send
  it now"): the button is the user's OK for exactly the stated bounded action.
  Dispatch that action to a subagent, then record and report the result. If the
  stated outcome is long or hands-on, start a Build session with the next steps
  as the brief and record its ID.
- **Look into this first:** dispatch the read-only investigation named in the
  label to a read-only subagent, change and send nothing, and report what it
  found in chat; the card stays open.
- **Hand to a session:** start a Build session (skill: Dispatch) with the
  card's next steps as the brief, or task the existing session the card names,
  and record the session ID on the item.
- **Approve and post / Approve and task (named session):** send the approval
  to the named existing session with the exact text or scope the card names,
  then record it.
- **Close it now / Mark handled:** close as the skill's Closing section says,
  with the evidence.
- **Park:** move the item to Parked with its until date.
- **Skip for now:** keep it ranked and record the skip; the counter keeps
  counting.
- **Explain:** answer in plain words in the session, and ask again on the next
  block.
- **Task-app rows:** apply only the change the card named and log it.
  - **I know — still owed:** record `Quiet until: YYYY-MM-DD` (default 7 days
    from today; use a date in the note if given). Do not touch ScoreDo.
  - **Mark done:** complete only that task in ScoreDo.
  - **Move do date:** set the do date from the note; if no date is given, use
    the date in the label or ask a one-line follow-up.
- **Groups:** apply per selected entry; a note naming individual entries
  overrides the group button for those entries.
