---
name: jk-interview
version: "1.0.2"
description: "Use when the user asks for an interview, stress test, or challenge about a plan, decision, or idea."
---

# Interview

Make load-bearing decisions explicit before action.

## Trigger

Use only explicit interview, stress-test, or challenge requests, not routine clarification.

## Build the tree

1. Restate the goal and desired outcome.
2. Track settled decisions, open decisions, and their dependencies.
3. Find the **frontier**: open decisions whose prerequisites are settled.
4. Find environmental facts with tools; ask the user for decisions and preferences.

Do not ask downstream questions while upstream decisions remain open.

## Ask rounds

Ask every current frontier question in one round through the harness's
structured question tool: OpenCode `question`, Claude `AskUserQuestion`, Codex
`request_user_input`, pi `ask_user_question`. Never write the questions as
prose, and never use a ❓/➡️ block.

One decision per question, with concrete options. Each option carries a
description with its trade-off; name your recommendation inside that
description instead of adding a separate paragraph. A question with no tool
available falls back to a numbered list of options, each with its trade-off, and
your recommendation named.

Apply the answers, discard ruled-out branches, calculate the next frontier, and never repeat settled questions. If an answer changes an earlier decision, surface the consequence and rebuild the frontier.

## Assumption checkpoint

When the remaining questions are refinements rather than blockers, pause and make stopping visible. Put the assumptions and the reason in the message, and offer the three choices through the question tool rather than as a prose block:

```text
I think we're at a good place to stop.

If we move on, I will assume:
- <assumption>
- <assumption>

I recommend stopping because <reason>.

If we continued, the next frontier would be:
1. **Top question:** <highest-leverage question>
2. <next question>
3. <next question>
```

The question tool carries: **Move on** — accept the assumptions and synthesize; **Continue** — ask the displayed frontier; **Correct** — revise an assumption or recommendation first.

Show actual next questions, mark the highest-leverage one, and explain why stopping is reasonable. Do not implement after **Move on**; synthesize first. After **Correct**, update the tree. The user may stop at any time.

## Synthesize

Summarize the goal, decisions, assumptions, risks, deferred questions, and next action in the conversation. Do not write files, create tickets, invoke another skill, or implement automatically.
