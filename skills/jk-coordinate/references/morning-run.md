# Morning run: report, form and housekeeping

The skill's "Morning run" section is the procedure; this file holds the rules
it points to. These rules are shared across every coordination home and win
over a home README wherever they overlap. The home README still owns that
home's report shape, length, sources and extra steps.

## Unattended rules

A scheduled run has nobody watching. Until the user answers its form:

- it never starts, messages or steers another session, and never uploads,
  posts, comments or writes anything outside the coordination home;
- it never asks through the question tool, which would stall the run; it asks
  once, with the form, at the end;
- it reads secrets only from the files the home's `collector.json` and README
  name, never by guessing paths;
- it never restarts timers, services or agents, including its own.

The wrapper that starts the run archives the home's earlier triage sessions
(except one that is busy) before it starts, so the run itself archives nothing.

## The report

- Lead with the new / changed / resolved / unchanged counts, then follow the
  home README's sections. One line per item: the plain-language action, its
  age, a link and the raise condition's result.
- When a form follows, leave authorization phrases out of the chat; they stay
  in `NOW.md`. Without a form, each line ends with its phrase.
- Every open item appears somewhere: in full, in a collapsed line, or named in
  the remainder.
- Task-app picks are judgment, not a score dump: start from the score order,
  skip a routine chore with no clock today and name it in the skipped line,
  promote a dated or open-item-linked task and say why. `queued` signals
  intent, not that a task is due today: check its do date against the day.
  Dedupe against open items: one task, one line, never a second ask.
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
  reply that closes it, or its form row.
- **Waiting on / unchecked:** what is missing (the event, reply or access not
  yet seen), the check that would clear it and when it runs next, and for an
  unchecked item what was tried and why it failed.
- One line each still, using the compact form "done: <check → value>; not
  covered: <gap>; close: <reply>". Names alone, or "verified", never stand in
  for the check.

### Tuning offers

A tuning offer proposes something the form does not already ask. Before
offering one, check the ask list and the current state: never offer an away
line when one is set, when the user just said they are back, or when the form
already asks it; never offer to park or reschedule an item that has its own
row on the form. When the offer and an ask overlap, keep the ask and drop the
offer.

## Stable items and repeats

- Each item keeps its ID and title from the run that created it. Update the
  status, raise result and next steps; reword the title only when the work
  itself changed, and then say so in the diff. The ID is what the diff, the
  counter and the form all key on.
- `Shown: N since MM-DD` counts the runs that listed the item as an ask. It
  restarts when the user answers it or the item materially changes.
- At `Shown` 5 or more with no response, the item leaves the full ask list and
  joins one collapsed line: "Unchanged, no response: <title> (since MM-DD),
  ...". It stays ranked in `NOW.md`, and the form offers park or close on the
  whole group. It is never parked or closed without that answer.

## Old Inbox entries

An Inbox entry (an FYI) older than ten working days is offered for clearing as
one form row naming the entries. Cleared entries move to the home's log.

## Failing sources and repeated cleanup

A source failure or cleanup flag seen in three runs in a row gets one
`BACKLOG.md` entry: the first date, the evidence and a proposed fix. From then
on the report shows the one-line reference, and the form offers to hand the fix
to a Build session.

## Away mode

- `Away until: YYYY-MM-DD` near the top of `NOW.md` marks the user as away.
  The user sets it in plain words ("on vacation until Jan 4", in a reply or a
  form note), or by answering yes when the run sees a trip or vacation on the
  calendar with no line set and asks once on the form. "I'm back" clears it;
  it expires after its date.
- While away, the report leads with what moved (Done, new and changed items),
  then deadlines within 48 hours, outages and trip items. Everything else is
  one count, and the form covers only those items.
- When the README names sibling homes, the run writing the line copies it to
  their `NOW.md`. A home whose README says it skips while away is not run: its
  wrapper reads the line and exits before starting a session.

## The form

Open one form at the end of the run with `openchamber_render`, `ui` and
`answerLater: true`. Title it `Triage <Mon D>: <N> to decide`. The answer
arrives later in this session.

- **Asks:** one `Choice` per listed ask, named by the item ID, labeled with the
  plain title and age. Options: Do it, Skip for now, Park (two weeks unless the
  note gives a date), Close, Explain, Hand to a session. Each option has a
  description saying what happens, and a score, risk and value; the recommended
  option scores highest.
- **Task-app rows:** Done, Move to a date (in the note), Skip, Leave as is.
- **Groups:** one multi-select each for proposed closures, the collapsed
  repeats (park or close), old Inbox entries and backlog fixes to hand off.
- **Away:** the one yes/no question when the calendar suggests a trip.
- Keep the form to the report's items: at most fifteen ask rows plus the
  groups.
- **Rating bounds are hard limits of the UI parser:** `score` is an integer 1
  to 10, `risk` 1 to 5, `value` 1 to 5, on every option of every `Choice`. One
  value outside its range (a `value: 8`, as on 12-16) makes the parser reject
  every `Choice`, and the user sees raw source instead of a form. Check every
  option against these bounds before calling the tool.

After the form opens, send one notification where the harness offers one:
"Triage: <N> new, <M> urgent, form waiting." Then end the run.

## Applying the answer

- **Do it / Hand to a session:** start a Build session with the item's next
  steps as the brief (skill: Dispatch), or send it to the existing session the
  note names, and record the session ID on the item.
- **Close:** close as the skill's Closing section says, with the evidence.
- **Park:** move the item to Parked with its until date.
- **Skip for now:** keep it ranked and record the skip; the counter keeps
  counting.
- **Explain:** answer in plain words in the session, and ask again on the next
  form.
- **Task-app rows:** apply only the change the row named (complete, new do
  date, skip) through the home's task-app access, and record it on the item.
- **Groups:** apply per selected entry.
- A note without a choice is an instruction; follow it, or ask on a small
  follow-up form when it is unclear.
