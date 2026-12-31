---
task_id: "0454"
status: superseded
iteration: 0
proof: []
notes: "Superseded — this amended 0454 spec was delivered while the same task was already claimed in active/; the work (including both amendments) is staged at mailbox/staged/0454-writing-app-play-area.md in the same commit as this note. Left here so no second 0454 is picked up."
---

# 0454 — Writing app: Play area (free-flow story back-and-forth) on the story-bible memory

## Assignment
- Hermes: mailbox reader, route the build to Newton via Herdr if he is
  earning work under the crew reset; otherwise build it yourself on
  Flash. You own integration, backup, deploy to writing.nordtronics.io,
  and the live end-to-end proof.
- Nova: peer review before deploy if the app code goes through GitHub.
  If it does not, say so in the reply — skipped, never faked.
- Juno: verifies the staged reply against live behavior and proof.
- Seat: Flash. Report tokens + estimated USD in the staged reply,
  build cost and per-Play-session estimate.

expect-reply-within: 72h

## Context
Bethany's writing app (writing.nordtronics.io) is a creative-writing
agent with two methods (Stephen + Bethany, Dec 31, 2026):
1. Structured writing (exists): exercises, closed-loop peer review,
   Develop conversations (task 0223), manuscript + story bible,
   download/export.
2. Free-flow writing to spur inspiration (THIS TASK): a SEPARATE AREA
   where Bethany goes back and forth on a story with the agent —
   not an "I'm stuck" button. She currently does this in Zeta AI
   (Scatter Lab story-chat) on the free tier; its memory is terrible
   (memory is Zeta's paid upsell). Her words from Nov 19, still the
   failure to kill: zeta "forgets things often. I find myself
   repeating the same things over and over and then it just brings
   random weird characters or it forgets main characters and it's
   really frustrating."
Stephen, Dec 31: "she wants to make sure the memory is the portion
that stays. It's very important about the memory." And: the memory
should be "a bubble diagram or some sort of diagram of her writing,
then put that into a markdown."

## Task
1. **Provider/state gate first.** Report what the app runs on today:
   deployed version, provider/model live (real DeepSeek key or stub?),
   Develop mode state from 0223 (built / partial / absent), story
   bible state, export state. If the provider is still a stub, STOP
   and report before building Play on it.
2. **Memory core — story bible as markdown.** Per project, one
   markdown bible: characters (name, role, personality, relationships,
   voice, current state), world/setting facts, timeline, settled
   decisions, open threads. Entities and their connections — the
   bubble diagram flattened to markdown. Human-readable, Bethany can
   read and hand-edit it, exportable/downloadable like her works.
   Loaded into every Play (and Develop) conversation from the start,
   however long the thread runs. Canon rule from 0223 binds: never
   drop/rename a main character, never invent a named character as
   canon; proposals are labeled suggestions until Bethany saves them.
   Bible updates only by preview-and-confirm merge, never silently.
   If 0223 already built a bible, extend it to this shape; do not
   build a second memory system beside it.
3. **Play area.** Its own room in the app, distinct from
   Review/Develop. Turn-by-turn scene play: Bethany writes a
   line/action (as a character or narrator), agent answers as the
   rest of her cast from the bible. Mechanics:
   - Smart Reply: suggest her next line when stuck.
   - Regenerate: another take on the agent's last reply.
   - Pencil edit: rewrite/steer the agent's reply.
   - Play button: agent continues the scene solo a few turns.
   - Scene start: pick character + situation from the bible, or
     freeform opening.
   Sessions persist per project; leave and return, agent remembers
   via bible + session history.
4. **Merge.** Any scene she loves: preview-and-confirm into the
   manuscript and/or bible entries (new facts learned in play).
   Nothing applies without her confirm. Unmerged play never touches
   the manuscript or bible.
5. **Deploy** to writing.nordtronics.io, bump PWA cache version,
   back up app data before any schema change. Password gate stays.
   Warm theme stays — warmth is a requirement, not polish.

## Out of scope
Marketplace/plot discovery, plugins (diary/texts/snapshot), visual
novel, currency/ads, public sharing. Bethany-first, private.

## Success criteria / proof bar
1. Gate report with live evidence (version, provider, Develop/bible/
   export state).
2. Memory test: seed a bible with 3+ characters, a timeline, a
   settled decision. Fresh Play session: agent correctly uses a
   character trait/relationship, a past event, and honors the
   settled decision without contradicting it. Play 10+ turns, close,
   reopen in a fresh session: agent still holds the thread and cast.
   No invented canon characters; no dropped main characters.
3. Bible markdown shown in proof: readable, editable, downloadable.
4. Each Play mechanic demonstrated live: turn-by-turn, Smart Reply,
   Regenerate, pencil edit, Play button, scene start from bible.
5. Merge preview-and-confirm demonstrated; unmerged scene leaves
   manuscript/bible untouched.
6. Tokens + estimated USD: build, and per-Play-session estimate.
7. Bethany playtests; her memory verdict gates close — does it
   remember?

## Amendment (Stephen, Dec 31, 2026)
- Name: the free-flow area is the **Play Arena** (Stephen hears "play
  area" as "play arena" and likes it). Label it that in the UI.
- Look at Zeta (Scatter Lab story-chat) and build similar but not the
  same: ideas and best practices are good to copy — turn-by-turn scene
  play, Smart Reply, Regenerate, pencil-edit steering, Play button,
  scene starts, zero-friction entry (open app, one tap, in a scene).
  Do NOT copy code, assets, text, or branding. Our edge is memory:
  story-bible markdown, whole-work recall, merge into her book.
- Zero-friction bar: count taps from opening the app to first line of
  a scene; report the number in the staged reply. If it takes more
  taps than Zeta, it is not done.

## Amendment 2 — cost tracking (Stephen + Bethany, Dec 31, 2026)
Bethany is a little concerned about cost; Stephen expects it is
minuscule but wants it measured, not assumed. The app must track
tokens run through it and cost, with a clear unit of cost:
- Log tokens in/out per request, tagged by mode (Review / Develop /
  Play Arena) and project.
- Show running totals in the app (Bethany-visible, plain language):
  today / this month, tokens and estimated USD at the provider's
  published rates. State the rate basis in the UI footer.
- Report in the staged reply: measured tokens + estimated USD for a
  realistic Play session (20 turns), a Develop thread, and a review,
  so Stephen and Bethany see the unit cost of each. Flash rates;
  note peak-window pricing if it applies to the app's key.
- No silent spend: if a monthly cap setting is cheap to add, add it
  (warn, do not hard-stop mid-scene without Stephen's word).
