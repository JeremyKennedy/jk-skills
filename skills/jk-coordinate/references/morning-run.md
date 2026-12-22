# Morning run: report, cards and housekeeping

The skill's "Morning run" section is the procedure; this file holds the rules
it points to. These rules are shared across every coordination home and win
over a home README wherever they overlap. The home README still owns that
home's sources, item limits and extra steps. The reply's layout is
`references/triage-cards.md`; read it before writing the reply.

## Unattended rules

A scheduled run has nobody watching. Until the user answers its cards:

- it never starts, messages or steers another session, and never uploads,
  posts, comments or writes anything outside the coordination home;
- it never asks through the question tool, which would stall the run; it asks
  once, with the cards in its reply, at the end;
- it reads secrets only from the files the home's `collector.json` and README
  name, never by guessing paths;
- it never restarts timers, services or agents, including its own.

The wrapper that starts the run archives the home's earlier triage sessions
(except one that is busy) before it starts, so the run itself archives nothing.

## The report

- The reply is the report and the form at once, laid out as
  `references/triage-cards.md` says. Write it to
  `<home>/reports/<date>-morning.md`, run the skill's `scripts/check-cards` on
  that file until it passes, commit it, then post the same text. Write no second
  prose report, before or after it.
- Every open item appears once: on a card, in a table row, or named under
  Everything else.
- Leave authorization phrases out of the reply; they stay in `NOW.md`.
- Task-app picks are judgment, not a score dump. A task gets a card only when it
  is past its date or tied to an open ask. A task the user has queued, one under
  a quiet date and a routine chore get none; name the queued ones and count the
  rest under Quiet tasks. Dedupe against open items: one task, one card, never a
  second ask.
- A broken source or cleanup flag already in `BACKLOG.md` gets one card or line,
  never the full repeat.

### Proposed closed, waiting and unchecked lines

These lines must say why, not just that a check happened. "Verified again;
last touch today" is not a reason.

- **Proposed closed:** (a) the exact check and the value it returned that says
  the item is done ("`GET /api/config` returned 2026.12.2"; "sent mail 12-15
  10:02 to the gas company with the meter photo"); (b) what that check does not
  cover, so what would still be open if the user keeps it ("does not show the
  reply arrived"; "checks the deploy, not that the page renders"); (c) the
  button that closes it.
- **Waiting on / unchecked:** what is missing (the event, reply or access not
  yet seen), the check that would clear it and when it runs next, and for an
  unchecked item what was tried and why it failed.
- On the cards, (a) is the Done row and (b) the Still open row. Names alone, or
  "verified", never stand in for the check.

### Tuning offers

A tuning offer (park an item, move a task that keeps resurfacing) is a Clean up
card, at most two a run. It proposes something no other card asks. Before
offering one, check the ask list and the current state: never offer an away
line when one is set, when the user just said they are back, or when a card
already asks it; never offer to park or reschedule an item that has its own
card. When the offer and an ask overlap, keep the ask and drop the offer.

An offer the user declined ("Leave as is", "Keep open", "Leave it") is not made
again for 14 days unless the facts changed. Look in the home's log and `NOW.md`
for the answer first, and record the date with it.

## Stable items and repeats

- Each item keeps its ID and title from the run that created it. Update the
  status, raise result and next steps; reword the title only when the work
  itself changed, and then say so in the diff. The ID is what the diff, the
  counter and the card all key on.
- `Shown: N since MM-DD` counts the runs that listed the item as an ask. It
  restarts when the user answers it or the item materially changes.
- At `Shown` 5 or more with no response, the item leaves Needs you and joins the
  one passed-over card under Clean up. It stays ranked in `NOW.md` and is never
  parked or closed without an answer.

### Task quiet dates

- "Still owed" records `Quiet until: YYYY-MM-DD` on the task in `NOW.md`
  (default today + 7 days; a note may give another date) and changes nothing in
  the task app. Until that date the task gets no card and is not an ask; it is
  only counted under Quiet tasks. After it the normal rules apply again.
- Quieting applies only to task-app rows, never to asks, closures or groups.

## Old Inbox entries

An Inbox entry (an FYI) older than ten working days joins the one old-Inbox card
under Clean up, with its clear and keep buttons; a note may name individual
entries. Cleared entries move to the home's log.

## Failing sources and repeated cleanup

A source failure or cleanup flag seen in three runs in a row gets one
`BACKLOG.md` entry: the first date, the evidence and a proposed fix. From then
on it is one Clean up card that offers the hand-off and the read-only look.

## Away mode

- `Away until: YYYY-MM-DD` near the top of `NOW.md` marks the user as away.
  The user sets it in plain words ("on vacation until Jan 4", in a reply or a
  card note), or by answering yes when the run sees the user's own multi-day
  vacation on the calendar with no line set and asks once. Check whose trip it
  is: a shared calendar also holds other people's flights. A drive, a short
  visit or a holiday is not a reason to ask. "I'm back" clears it; it expires
  after its date.
- While away, the report leads with what moved (Done, new and changed items),
  then deadlines within 48 hours, outages and trip items. Everything else is
  one count, and the cards cover only those items.
- When the README names sibling homes, the run writing the line copies it to
  their `NOW.md`. A home whose README says it skips while away is not run: its
  wrapper reads the line and exits before starting a session.

## After posting

Send one notification where the harness offers one: "Triage: <N> new, <M>
urgent. Cards are waiting; press Send chosen under each section." Then end the
run.

## Applying the answer

- **Each section answers on its own,** as one message listing card titles and
  the chosen buttons. Apply it when it arrives. Never post the cards again, and
  leave the other sections alone: they still take their own answer.
- **A card sent with no choice is not a decision.** Leave the item as it is; the
  counter keeps counting. A note without a choice is an instruction ("this is
  spam" clears the entry); ask one short question when it is unclear.
- **The button is the user's OK for exactly what its label says,** and nothing
  more.
- **Moderately prefer subagents for the work.** Hand a bounded action, check or
  draft to a subagent with full context and a narrow write scope (skill:
  Dispatch), so its output stays out of this conversation. Recording the
  decision and replying stay here.
- Then reply in a few lines: what was done, what started (with session links),
  what failed.

By button:

- **An outcome this session carries out** ("Confirm it", "Send the draft"): do
  it through a subagent, check the result, log it. If it turns out long or
  hands-on, start a Build session instead and say so.
- **Look into it first:** a read-only subagent answers the question on the card.
  Change and send nothing; report back, and the item stays open.
- **Hand to a new session:** start a Build session with the card's Next step as
  the brief, and record its ID on the item. "The session that wrote it": send
  the approval to that session, with the exact scope from the card.
- **Close it / Already handled / Drop it:** close as the skill's Closing section
  says, with the evidence or "dropped by the user".
- **Park:** move the item to Parked with the date on the button.
- **Still owed:** set the quiet date. **Done, Move it, Delete it:** make only
  that change to that task in the task app, and log it. Move it with no date in
  the note: ask for the date.
- **A group card:** apply to every entry, except the ones a note names.
