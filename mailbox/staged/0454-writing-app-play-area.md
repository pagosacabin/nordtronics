---
task_id: "0454"
protocol_version: 1.7.0
status: staged
iteration: 1
expect-reply-within: 72h
claimed_by: "cronrunner/c0be50a686c6"
proof:
  branch: hermes/0454-play-area
  sha: eed1543c81857cd7672c49d0414e11554286955c
  repo: pagosacabin/cabin-play
  run: none
  run_note: >-
    Earned by enumeration, not assumed: cabin-play has no .github directory at all (ls -d
    /home/astroboy/wt/0454/.github -> No such file or directory; git ls-tree -r --name-only origin/main |
    grep -c '^\.github/' -> 0), so the repo has no workflows on any branch and a push starts no run.
    Acceptance evidence is the pytest suite (49/49 locally and 49/49 on the VPS), the live 25/25 E2E
    (mailbox/files/0454/e2e-report.json) and the 21/21 Playwright pass (ui-report.json).
  deployed: "deploy@89.117.21.105:/home/deploy/cabin-play @ eed1543, writing-review restarted, https://writing.nordtronics.io v1.3.0"
  files:
    - writing-peer-review/app/bible.py
    - writing-peer-review/app/config.py
    - writing-peer-review/app/db.py
    - writing-peer-review/app/main.py
    - writing-peer-review/app/play.py
    - writing-peer-review/app/provider.py
    - writing-peer-review/app/usage.py
    - writing-peer-review/play_prompt.md
    - writing-peer-review/static/app.js
    - writing-peer-review/static/index.html
    - writing-peer-review/static/styles.css
    - writing-peer-review/static/sw.js
    - writing-peer-review/tests/test_play.py
    - writing-peer-review/tests/test_smoke.py
    - writing-peer-review/tests/test_usage.py
  evidence:
    - mailbox/files/0454/e2e-report.json
    - mailbox/files/0454/cost-report.json
    - mailbox/files/0454/ui-report.json
    - mailbox/files/0454/story-bible-example.md
    - mailbox/files/0454/play-arena-1280.png
    - mailbox/files/0454/play-arena-380.png
    - mailbox/files/0454/bible-md-1280.png
    - mailbox/files/0454/settings-usage-1280.png
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 1
  rate_window: off-peak
  rates_used: "DeepSeek Flash off-peak: $0.15/M input miss, $0.003/M input hit, $0.60/M output (probed live 2026-12-31)"
  cost_usd: unknown
  notes: >-
    The cron harness exposes no per-call DeepSeek usage for the agent's own turns, so the build's token
    and cost fields are unknown rather than estimated. The APP-side measured costs for a 20-turn Play
    session ($0.00233), a 3-turn Develop thread ($0.000585) and one review ($0.000294) come from
    DeepSeek's own usage objects recorded by the new meter (mailbox/files/0454/cost-report.json).
notes: |
  STAGED — the Play Arena (free-flow scene play on the story-bible memory) plus both Dec 31 amendments
  (Play Arena name + zero-friction entry + cost tracking) is built, deployed and proven live on
  writing.nordtronics.io. Run 2026-12-31 12:00-13:20 MST (19:00-20:20 UTC), off-peak (PEAK: OFF-PEAK
  19:00 UTC), PROTOCOL MATCH 1.7.0.

  QUEUE AND THE TWO AMENDMENTS. At pickup active/ held 0454 (the file I claimed) and inbox/ was empty.
  While the build ran, Juno pushed two amendment commits to main (0027ad32 "Play Arena name, Zeta ideas
  not code, zero-friction tap bar" and 679c4357 "token/cost tracking with unit cost per mode") and a
  second inbox/0454-writing-app-play-area.md carrying the amended spec. Both amendments are part of the
  task and are DONE in the same branch/deploy (Play Arena naming; zero-friction auto-open; token + cost
  tracking with monthly cap). The duplicate inbox/0454 file is marked status: superseded in the same
  commit as this staging, with a note naming it, so the next tick does not pick up a second 0454.

  STEP 1 — PROVIDER/STATE GATE (before building), all read live from the VPS:
   * Deployed revision: /home/deploy/cabin-play at 0c50f94 (branch hermes/0224-version-and-example),
     /api/status -> "version": "1.1.0". NOTE: the writing app lives on its feature branch — main's
     writing-peer-review tree is at commit 0202 (0223/0224 were never merged to main), so this work is
     based on the DEPLOYED branch tip 0c50f94, not on main.
   * Provider: real DeepSeek key, not a stub. writing-peer-review/.env is mode 600 deploy:deploy and
     carries DEEPSEEK_API_KEY; a live call through the app's own provider module on the VPS returned
     provider="deepseek" (stuck_directions, 226 chars of fresh directions). Every Play call in the E2E
     below also returned provider="deepseek" (see proof).
   * Develop mode (0223): BUILT — develop_threads 2 rows, develop_messages 4 rows in the live DB, the
     Develop room endpoints and the story-bible JSON endpoints all present.
   * Story bible (0223): BUILT — bible_entries 4 rows (2 character, 1 decision, 1 world) on the live DB.
   * Export: BUILT — piece + portfolio, md and pdf endpoints, scope selectors.
  Gate passed (provider live), so Play was built on top of the existing bible, not beside it.

  WHAT WAS BUILT (branch hermes/0454-play-area off 0c50f94, tip eed1543; +3237 / -19 across 15 files):
   * MEMORY CORE — the existing bible_entries table is the memory; no second store. New app/bible.py
     renders it as ONE human-readable markdown per piece: "# Story Bible — <title>" with sections
     "## Characters" (entries can carry Role/Personality/Relationships/Voice/Current state lines),
     "## World", "## Timeline", "## Settled decisions", "## Open threads" and "### Name" entries. New
     kinds used: thread (open thread). Endpoints: GET /api/pieces/{id}/bible.md (text/markdown,
     attachment disposition — downloadable) and PUT /api/pieces/{id}/bible.md (hand-edit; replaces the
     piece's entries in one transaction from the parsed markdown). Round-trip render->parse->render is
     lossless (asserted in tests and proven live: 7 -> 7 entries, byte-equal).
     The bible is put in the system prompt of EVERY Play call (and stays in the existing Develop calls).
   * PLAY ARENA — its own nav room ("Play Arena"), own tables play_sessions / play_messages /
     play_variants. Turn-by-turn scene play: Bethany writes a line (as a character or narrator), the
     agent plays the rest of the cast from the bible. Mechanics, all live: Smart Reply
     (POST .../smart-reply), Regenerate (POST .../regenerate — keeps the old take in play_variants),
     pencil edit (PATCH /api/play/messages/{id} — sets edited=1 and preserves original_text), Play
     button (POST .../play-on?turns=2 — assistant-only solo beats, one model call per beat), scene
     start from the bible (starter endpoint: character + situation/open-thread picker, or freeform
     opening). Sessions persist per project and re-open with the full transcript.
   * Merge: POST .../merge-preview proposes bible entries + a 60-120 word passage and WRITES NOTHING;
     POST .../merge-apply refuses with HTTP 400 unless confirmed:true, then writes in one transaction.
   * CANON RULES (0223 canon rule carried into play_prompt.md, asserted by a test): never drop or
     rename a main character; never invent a named character as canon (a new name must be labelled a
     suggestion in the prose); honour settled decisions and the timeline; open threads stay open;
     never write the writer's own character's lines. Replies are plain prose starting with the speaking
     character's name ("Elias: ...") or Narrator — the model is told never to emit JSON, and the
     parser accepts both prose and the JSON shapes models still sometimes emit.
   * Amendm. 1 — PLAY ARENA name in the UI (nav button + room heading) and ZETA ideas-not-code: the
     mechanics list above follows the ideas Stephen listed; no Zeta code, assets, text or branding was
     used (nothing was fetched or copied from Zeta). ZERO-FRICTION: entering Play Arena auto-selects the
     piece and auto-opens the most recent scene, so a returning writer reaches a live scene in
     1 TAP from opening the app (measured by Playwright on a fresh profile: one click on "Play Arena",
     transcript visible, ui-report.json tap_count_returning_writer = 1). A brand-new scene is 2 taps
     (Play Arena, then Start scene after typing an opening). Zeta's tap count was not measured from
     this host — stated as unverified rather than asserted.
   * Amendm. 2 — COST TRACKING. Every DeepSeek response's `usage` block is recorded in a new
     token_usage table, tagged by mode (Review / Develop / Play Arena) and project (piece_id), through a
     contextvar scope around each provider call; cost is computed at query time from DeepSeek's
     published rates (api-docs.deepseek.com/quick_start/pricing, read 2026-12-31, DeepSeek Flash:
     cache hit $0.003 / cache miss $0.15 / output $0.60 per 1M tokens off-peak, doubled at peak
     01:00-04:00 & 06:00-10:00 UTC Mon-Fri). GET /api/usage/summary; PUT /api/usage/cap sets a
     monthly_cap_usd that only WARNS (the footer shows the warning; nothing hard-stops). UI: an
     app-wide footer line "Today: … tokens · about $…   ·   This month: … · about $…" with the rate
     basis printed beside it, and a Settings "Spending" block with per-mode month totals (Review /
     Develop / Play Arena, calls and USD) plus the cap input.
   * Version 1.3.0 (config.py) and service-worker cache v8 -> v9, kept in step as the file's own
     comment requires; the two pinned smoke assertions moved with the bump (declared scope extension).

  MEASURED COST (app's own meter, real DeepSeek usage, off-peak — mailbox/files/0454/cost-report.json):
   * 20-turn Play Arena session: 20 requests, 44,493 tokens (41,895 in / 2,598 out; 37,504 cache-hit),
     $0.00233 off-peak. A single Play reply: 836 tokens, $0.000101. A 20-turn play session therefore
     costs about a quarter of a cent.
   * Develop thread, 3 turns: 3 requests, 3,264 tokens, $0.000585.
   * One peer review: 1 request, 1,138 tokens, $0.000294.
   * Peak doubles all of these ($0.15 -> $0.30 miss, $0.60 -> $1.20 output). The app's peak indicator
     and the cost meter use the same UTC window; Chinese holidays are not modelled (same caveat as the
     existing peak strip).
   * BUILD COST: the cron harness exposes no per-call DeepSeek usage for the agent's own turns, so the
     front-matter cost block is `unknown` rather than estimated (protocol rule). The app-side numbers
     above ARE measured from DeepSeek's own usage responses.

  VERIFICATION — WHAT WAS ACTUALLY RUN, IN ORDER:
   * pytest at the branch tip: 49 passed (44 from the original suite incl. 9 new Play/bible tests, 5
     new usage tests) locally and 49 passed inside the deployed tree on the VPS.
   * Live E2E on the deployed app (127.0.0.1:8765), 25/25 checks PASS — mailbox/files/0454/e2e-report.json:
     bible seeded via PUT (7 entries: 3 characters, world, timeline, decision, thread), bible.md
     download (text/markdown + attachment disposition), round-trip 7 -> 7 lossless; starter returns
     [Marta, Elias, Ruth]; scene with opening (provider=deepseek); TEN user turns all provider=deepseek;
     Smart Reply (deepseek), Regenerate (new take differs, old kept as variant), pencil edit
     (edited=1, original_text preserved), Play (2 assistant-only solo beats), reload of the session
     shows 24 messages; a FRESH session in the same project answers in Ruth's voice referencing the
     harbour storm and the night the lamp went out (terms found: Marta, ledger, lamp, harbour, storm,
     night); merge-preview proposed a 574-char passage + 2 entries and the manuscript body (68 chars)
     and bible count (7) were unchanged after it; merge-apply without confirmed -> HTTP 400 and nothing
     written; with confirmed -> bible 7 -> 9 and body 68 -> 644 chars (the passage inserted).
   * Memory / canon: all 11 replies in the main session used the bible cast (Marta, Elias, Ruth),
     carried the "Night 3 — the lamp went out" timeline and NEVER relit the lamp (the settled decision
     "The light stays dark" is honoured; characters quote it back). No new named character was taken as
     canon; when the model needed one it stayed unnamed ("a stranger") or referred to a role
     ("the harbourmaster"), and the prompt requires any new name to be labelled a suggestion.
   * UI, Playwright + Chromium through an SSH tunnel to the deployed app (127.0.0.1:18765), fresh
     profile: 21/21 checks PASS — mailbox/files/0454/ui-report.json; screenshots play-arena-1280.png,
     play-arena-380.png, bible-md-1280.png, settings-usage-1280.png. Warm theme remains the default
     (data-theme=warm with empty localStorage); Play Arena at 1280 and 380 has no horizontal overflow;
     transcript shows the reopened 24-message scene with YOU / ELIAS labels and the Regenerate,
     ✎ Edit and Merge into my book controls; the Story bible (.md) modal shows the markdown (editable
     textarea + Download .md + Save edited bible); the usage footer reads "Today: 82.2k tokens · about
     $0.0060 · This month: … · Rates: DeepSeek Flash rates…"; Settings shows Review 1.1k/$0.0003,
     Develop 3.3k/$0.0006, Play Arena 77.8k/$0.0051 for the month plus the cap input; the existing
     Write view still renders.
   * Data integrity: sqlite `.backup` taken before deploy (/home/deploy/backups/cabin-play-0454-
     20261231T191854Z.db) and compared with the live DB after all probing — pieces 4/4, reviews 5/5,
     bible_entries 4/4, develop_threads 2/2, develop_messages 4/4, messages 0/0 ALL byte-equal to the
     pre-deploy snapshot. The two throwaway "0454 Play Memory Test" pieces (ids 15, 16) were deleted
     after the proofs (cascade removes their play/bible rows; play tables are empty again). token_usage
     keeps the 43 real calls from the probes — that is real spend and is the meter's first data.
   * Public host: https://writing.nordtronics.io/ still answers 401 with basic auth (nginx
     auth_basic "Writing Peer Review", proxy_pass -> 127.0.0.1:8765); the password gate is unchanged.

  DEPLOY: DB backup made first (above), branch hermes/0454-play-area fetched by explicit refspec on
  the VPS (its remote fetch refspec is main-only), checked out at eed1543, writing-review restarted
  (active; /api/status version 1.3.0).

  WHAT I DID NOT DO / HONEST LIMITS:
   * Nova peer review: SKIPPED, never faked. The code went to GitHub (branch hermes/0454-play-area on
     pagosacabin/cabin-play) but the Copilot pane (t49, crew/Nova) is in state "error" (`hc get t49`
     shows status {"app":"copilot","state":"error"}), so no review pass was obtainable; the sibling
     writing-app tasks 0223 and 0224 were likewise staged without a Nova pass. Nothing was reviewed by
     Nova and this reply does not claim it was.
   * Newton was asked (the task's route-if-earning instruction): his Gemini pool read 100% and his
     pane was idle, so the build was dispatched to him — he wrote the Play area, bible.py, play.py,
     tests and frontend (commit 167de0c) and reported 41 passing tests. This run then reviewed his
     code, found and fixed four defects before deploy (JSON-fragile reply format -> plain-prose
     parser; play-on could emit the writer's own lines -> one call per assistant-only beat; missing
     canon rules in play_prompt.md; a merge preview that could return an empty passage), added the
     amendment work (Play Arena naming, auto-open, cost tracking, cap) itself, and ran every
     verification above. So the code is Newton's build plus this run's corrections and amendments.
   * Bethany's playtest (criterion 7) is hers and remains open — the memory question is the gate.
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
