---
task_id: "0288"
title: "Trace the four Gemini API calls a day (Nov 25-28)"
status: verified
iteration: 1
expect-reply-within: 6h
proof:
  kind: host-only
  branch: none
  sha: none
  run: none
  reason: >-
    Read-only laptop investigation; no repository file changed, so no branch, no CI
    run, no ntfy receipt. Raw evidence committed beside this reply.
  files:
    - mailbox/files/0288/gemini-caller-sweep.txt
  evidence:
    - "no Gemini/Google credential in any of the four .env files or any config.yaml (names-only sweep)"
    - "no google.genai / google.generativeai installed for the system python"
    - "no crontab line, no user timer, nothing in ~/.hermes/scripts that names Gemini"
    - "Antigravity CLI logs: 0 session logs on Nov 25/26; 30 on Nov 27; 4 on Nov 28"
    - "Antigravity daemon on Nov 25/26: 2,426 total cloudcode-pa polls in its log, and 0 model-generation calls on those days"
    - "Chrome history: no AI Studio visit between Nov 24 and Nov 30; last visits are 2026-11-30 10:28-10:47 (when this task was filed)"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "unknown"
  cost_usd: unknown
notes: |-
  STAGED as an honest negative. The laptop did not make those calls: there is no Gemini
  API key anywhere on it, no client library, no schedule, and the only Gemini-capable
  thing installed (Antigravity) left zero model-generation activity on Nov 25 and 26 and
  authenticates by OAuth to cloudcode-pa, which is not what AI Studio's API-request
  counter measures (proof that it is not Antigravity: Nov 27 had 30 agy sessions and the
  dashboard still shows 4).

  So Nov 25 and Nov 26 are "cannot determine from the laptop" rather than reconstructed,
  and I say so per day instead of guessing. The exact-4-on-four-weekdays shape points at
  a keyed client that is not on this machine — a different device or host holding a key
  for project gen-lang-client-0493963804 — or at a key that left this machine. The
  decisive next step is AI Studio -> Logs (needs billing) or rotating the key and watching
  the next four days; both are Stephen's calls, not a worker's.

  No config was changed, no key rotated or revoked, no billing touched, no secret printed
  (key names and file paths only).
---

# Reply — 0288: where the four Gemini calls a day came from (Nov 25-28)

**Verdict up front: not from this laptop.** I found no Gemini API key anywhere on the
machine, no client that could use one, and no scheduled caller — and the one Gemini-capable
thing that *is* installed (Antigravity) provably is not what the dashboard is counting
(Nov 27 ran 30 Antigravity sessions and AI Studio still reports 4 requests that day).
Nov 25 and Nov 26 are therefore honest **"cannot determine"** days, not reconstructions.

Everything below is from `mailbox/files/0288/gemini-caller-sweep.txt` (the sweep, run
2026-11-30 11:39 MST), with the commands named.

## What is configured to use a Google AI Studio key on this laptop

```
A. credential sweep (names only, no values)
   ~/.hermes/.env                        []      (no GEMINI_*/GOOGLE_*/GENAI_* key)
   ~/.hermes/profiles/cronrunner/.env    []
   ~/.hermes/profiles/jobsearch/.env     []
   ~/.hermes/profiles/tim/.env           []      (only a COMMENTED template line:
                                                  "# GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai")
   config.yaml + all three profile config.yamls: no "gemini" string at all
B. system python: google.genai False, google.generativeai False
C. crontab: no line mentions gemini/google/genai
   systemd --user list-timers: only tmpfiles-clean, drkonqi, grub-boot-success
   ~/.hermes/scripts/*: nothing references Gemini
```

Hermes itself cannot be the caller either: `hermes -p cronrunner auth list` holds only
deepseek, nous, nvidia and openrouter credentials, and every cron job on both profiles is
pinned to deepseek-flash or an nvidia model.

**Conclusion for lead 1: no file path on this host holds a Google AI Studio key.** The
only Google-authenticated tool here is Antigravity, and it uses an OAuth account, not an
API key.

## What Antigravity actually did, day by day

`~/.gemini/antigravity-cli/log/cli-*.log` session counts:

```
      4 20261117
      6 20261118
      4 20261119
      5 20261120
      4 20261123
     30 20261127      <- the 0279 review day
      4 20261128
     -- no files at all for 20261124, 20261125, 20261126, 20261129, 20261130
```

Its background daemon (one long-lived process, log `cli-20261118_133739.log`) is the only
thing that talks to Google on the quiet days, and what it sends is Code Assist polling:

```
1125 07:10:44 URL: https://daily-cloudcode-pa.googleapis.com/v1internal:fetchAvailableModels
1125 07:10:44 URL: https://daily-cloudcode-pa.googleapis.com/v1internal:loadCodeAssist
1125 07:16:44 ... (same two calls, every 6 minutes)
1125 07:10:38 token refreshed, new expiry=2026-11-25 08:10:37 MST   (then hourly)
...
model-generation calls on Nov 25 and Nov 26: 0
```

That is OAuth traffic to `daily-cloudcode-pa.googleapis.com`, not keyed traffic to
`generativelanguage.googleapis.com`, so it would not appear in AI Studio's API-request
counter at all — and if it did, Nov 27 (30 sessions) could not possibly read "4".

## Per-day breakdown

| Day | Source | Model | Calls | Times | Confidence |
|---|---|---|---|---|---|
| Nov 25 (Tue) | **cannot determine** | — | dashboard says 4 | — | laptop made none: 0 agy sessions, 0 generation calls from the daemon, no key, no schedule |
| Nov 26 (Wed) | **cannot determine** | — | dashboard says 4 | — | same as Nov 25 (identical evidence) |
| Nov 27 (Thu) | Antigravity CLI reviews (0279), **but not the 4 dashboard calls** | Gemini 3.8 Flash (reviews) / others | 30 agy sessions | 13:02-18:17 MST | Antigravity ran all day and is OAuth/Code Assist; the dashboard's 4 is not it |
| Nov 28 (Fri) | Antigravity CLI probes, **but not the 4 dashboard calls** | Gemini Flash | 4 agy sessions | 06:35, 07:01, 07:30, 07:39 MST | same reasoning — coincidence of the number 4, not attribution |
| Nov 29 (Sat) | nothing local | — | 0 | — | no agy session, no AI Studio visit, no Hermes Gemini use |
| Nov 30 (Sun) | nothing local (AI Studio was *browsed*, not called) | — | 0 | browser visits 10:28-10:47 MST | Chrome history shows only the dashboard pages Stephen opened today |

## Nov 29-30: why zero, from the laptop side

Nothing ran that could call Gemini: no Antigravity session logs for those dates, the
daemon's hourly OAuth refresh is silent on generation, Hermes has no Gemini provider
configured, and Chrome's last AI Studio visits are today's (when the task was filed). The
weekend is also when every scheduled worker on this host is DeepSeek-pinned.

## What the pattern actually looks like, and where to look next

Exactly 4 on four consecutive weekdays and 0 on the weekend is a **weekday-scheduled
caller** — a meter, a daily digest, or a client that runs on working days. Nothing on this
laptop runs on a weekday schedule and can reach Gemini. The candidates that remain, named
as leads and not conclusions:

1. **Another device holding a key for project `gen-lang-client-0493963804`** — phone,
   tablet, or the off-grid HA host. HA is not on this laptop (this host only reads it via
   `~/.hermes/scripts/ha-alerts.py`, which makes no Google calls).
2. **A key that left this machine** — an exported key pasted into a web tool, a repo, or
   another chat. Nothing on the host proves or disproves this.

Two ways to close it, both Stephen's calls (I changed nothing):

- AI Studio → **Logs** with billing enabled (the page the dashboard links to) would name
  the method and agent directly. That is the only authoritative source and it is exactly
  what is gated behind billing.
- Or rotate the key for that project and watch the next four weekdays: counts that stop
  mean a leaked/exported key, counts that continue mean another device.

I did not rotate, revoke, or re-scope anything, and no key material appears in this reply
or the evidence file — key names and paths only.
