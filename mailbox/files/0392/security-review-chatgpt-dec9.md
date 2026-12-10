# Pocket Conquest — Security Review
**Review date:** December 9, 2026  
**Scope:** `pocket-conquest-dec9.zip` — bridge API, game-state handling, browser client, hardening tests, and systemd service files.

## Executive summary

**Release recommendation: Hold public launch until the authorization and game-state integrity issues are addressed.**

The source package contains several good operational protections, including bounded request-body handling, strict parsing in the HTTP layer, atomic state-file replacement, restrictive file permissions, and meaningful systemd sandboxing.

However, the current API trusts too much game state supplied by the browser. The move endpoint can accept a client-submitted board state rather than validating a requested action against the server's stored state. The API also has no separate player-seat authentication. These are the principal risks if Pocket Conquest is exposed as a shared or competitive multiplayer service.

The risk is more limited if the game remains a single-player experience against Juno and game IDs are not exposed to other users. Even in that mode, the server should not treat browser-supplied state as authoritative.

### Key findings

| ID | Severity | Finding |
|---|---|---|
| PC-01 | High | No seat-level authentication; possession of a game ID effectively grants access |
| PC-02 | Critical for competitive integrity | Client can submit a forged or modified board state |
| PC-03 | High | Move endpoint can adopt unknown, caller-chosen game IDs |
| PC-04 | High for hidden-information multiplayer | Full board/fog data is exposed to the browser |
| PC-05 | Medium | Rate limits are global; GET polling is not rate-limited |
| PC-06 | Medium | Thread-per-connection server can be stressed by concurrent connections |
| PC-07 | Medium | Concurrent moves can race and overwrite one another |
| PC-08 | Configuration-dependent | CORS is permissive when no allowlist is configured |

---

## Findings

### PC-01 — No seat-level authentication

**Severity:** High for shared or competitive multiplayer.

The game read and move routes do not require a separate player credential. The game ID is therefore functioning as a bearer credential: a caller who knows the ID can read the game and submit moves.

The game ID is generated with `secrets.token_hex(8)`, giving it 64 bits of randomness. That is not a reason to assume practical brute-force discovery is easy. The more important design issue is that the ID is the only access boundary: it does not distinguish the Nord seat from the Ember seat, and it does not provide a way to revoke or rotate one player's access independently.

**Evidence in the package**
- `server.py`, `do_GET`: game retrieval checks origin policy and looks up the game, but does not authenticate a seat.
- `server.py`, `do_POST`: game creation and move handling do not validate a seat token or authorization header.
- `game_state.py`: game IDs are generated using `secrets.token_hex(8)`.

**Recommendation**
- Issue separate, high-entropy credentials for each seat.
- Store only a hash of each seat credential where practical.
- Require the appropriate seat credential for every read and write.
- Make read permissions explicit; a player should receive only the view that their seat is allowed to see.
- Keep administrative and recovery credentials separate from player credentials.

**Risk qualification:** If the product remains strictly single-player against Juno, this is less severe than it would be for public PvP. It is still worth correcting before introducing separate human seats.

### PC-02 — Client-controlled board and game state

**Severity:** Critical for competitive integrity; high overall.

The move endpoint accepts a full game position from the client and adopts it as the position to continue from. The comparison against the stored game checks whether the submitted ply is older; it does not prove that the submitted position is a legitimate continuation of the stored position.

As a result, a client can potentially modify game attributes such as armies, gold, ownership, technology, or other state represented in the submitted position, then ask the server to continue the game from that altered position.

**Evidence in the package**
- `server.py`, move handling: parses the posted state, checks the submitted ply against the stored ply, adopts the submitted position, then calculates and applies the AI response.
- `GameStore.adopt` stores the adopted position.
- The README describes the page/client state conversion as authoritative.

**Recommendation**
Move to a server-authoritative game model:

1. The server owns the canonical game state.
2. The client submits an action or ordered set of turn actions, not a replacement board.
3. The server validates the action against the stored position and the active seat.
4. The server applies the action using the game rules.
5. The server resolves the AI turn, if applicable.
6. The server stores the resulting canonical state and returns a filtered view.

Do not attempt to solve this by adding more client-side validation. A modified browser can bypass client checks.

### PC-03 — Unknown game IDs can be adopted through the move route

**Severity:** High.

The `GameStore.adopt` path accepts a valid-looking 16-character lowercase hexadecimal ID when that ID is not already present. The move route invokes this path when handling a game ID that does not exist.

This means a caller can create a game under a caller-chosen ID through the move route, rather than using the normal game-creation route. That path uses the general request limiter rather than the stricter creation limiter.

This can allow unwanted game creation and resource consumption, including AI work, without going through the intended creation controls.

**Evidence in the package**
- `game_state.py`, `GameStore.adopt`: creates a game when the supplied ID is unknown and syntactically valid.
- `server.py`, move route: invokes adoption for an unknown game ID.
- The normal creation route uses `CREATE_LIMITER`; the move route uses the general `LIMITER`.

**Recommendation**
- Reject unknown IDs on the move route with `404 Not Found`.
- Keep game creation exclusively on the create route.
- If recovery or import is required, use a separate authenticated recovery flow.
- Ensure every path that can create a game is subject to creation limits and abuse controls.

### PC-04 — Fog of war is not a security boundary

**Severity:** High if hidden information is intended to be protected in PvP.

The server response includes broad game-state information, including tile data and fog-related information. The browser's rendering code can mask values for display, but the full information is already present in browser memory or the response payload.

The frontend's `statePayload` function defaults its `mask` option to false. Calls used for the Juno interactions construct state payloads without requesting masking.

This is not necessarily a serious issue for a user playing alone against Juno: the user can inspect their own browser and choose to reveal information to themselves. It becomes a fairness and confidentiality issue when one human player must not see the other player's hidden information.

**Recommendation**
- Keep the canonical full board on the server.
- Generate a separate filtered response for each seat.
- Filter hidden tile values and other private information before serialization.
- Do not send hidden information to the browser and rely on the UI to conceal it.
- Add tests that assert forbidden information is absent from each seat's API response.

**Important:** Masking the existing browser payload is not sufficient if the full state has already been sent to the client.

### PC-05 — Rate limiting is global and GET polling is not limited

**Severity:** Medium.

The package defines global token buckets. The general limiter defaults to 60 requests per minute with a burst of 10; the create limiter defaults to 20 per minute with a burst of 5.

The GET game-state route does not use a rate limiter. The limiters are global rather than per IP or per game, so one caller can consume capacity that affects other players. The unknown-ID adoption path also bypasses the stricter creation limiter (see PC-03).

**Recommendation**
- Add GET polling limits.
- Apply per-IP and per-game limits in addition to global safety caps.
- Keep a separate creation limit.
- Add a provider-spend or AI-call budget, with alerting and a hard ceiling.
- If deployed behind a reverse proxy, trust forwarded client-IP headers only from explicitly configured proxy addresses.

### PC-06 — Thread-per-connection resource exposure

**Severity:** Medium.

The server uses `ThreadingHTTPServer`. A bounded semaphore (`SLOTS`) protects portions of POST processing, but it does not prevent the HTTP server from creating a thread for each incoming connection. GET requests do not acquire the same processing semaphore.

The package does include useful request protections, such as a header timeout, maximum header size, body-size limit, and rejection of chunked request bodies. Those controls reduce some abuse cases but do not fully bound concurrent connection/thread growth.

**Recommendation**
- Put the service behind a properly configured reverse proxy.
- Configure connection and request limits at the proxy.
- Consider a bounded worker architecture or a server with explicit concurrency limits.
- Monitor active connections, worker utilization, memory, and request latency.

### PC-07 — Concurrent moves can race

**Severity:** Medium.

The move flow reads the stored position, validates the submitted ply, performs AI work, and later writes the result. The read/check/model-call/write sequence is not atomic per game.

Two requests for the same game can therefore read the same starting position, both invoke AI, and then overwrite one another. The last write can win, losing the other request's work or producing confusing turn behavior.

**Recommendation**
- Use a per-game lock around the complete move transaction, including AI resolution and persistence; or
- Use a version number and compare-and-swap when committing the resulting state.
- Add an idempotency key for move requests so retries do not execute the same turn twice.
- Return a conflict response when a request is based on a stale game version.

### PC-08 — CORS is permissive when no allowlist is configured

**Severity:** Configuration-dependent.

The CORS implementation returns the requesting origin (or `*`) and permits GET, POST, and OPTIONS. The `origin_allowed` check allows any origin when no allowlist is configured.

CORS is not authentication and does not stop direct API clients. It is a browser-origin policy, not an access-control system.

**Recommendation**
- Configure an exact origin allowlist for the deployed site.
- Do not use wildcard origins for an authenticated production service.
- If adding an `Authorization` header, include it in the allowed request headers.
- Keep seat authentication and authorization independent of CORS.

---

## Existing protections worth keeping

The package already contains several sound defensive measures:

- Request-body size limits.
- Header-size and header-timeout controls.
- Rejection of chunked request bodies.
- JSON and request-shape validation.
- Handling for malformed requests, unsupported paths, and unsupported methods.
- Atomic state-file replacement.
- Restrictive state-file permissions (`0600`).
- Systemd service sandboxing, including:
  - `NoNewPrivileges=yes`
  - Empty capability bounding and ambient capability sets
  - `PrivateTmp=yes`
  - `PrivateDevices=yes`
  - `ProtectSystem=strict`
  - `ProtectHome=read-only`
  - Separate state directories for the bridge and preview services

These protections provide a good foundation. They do not compensate for missing seat authorization or client-authoritative game state.

---

## Test coverage assessment

The package includes `hardening.py` checks for several HTTP-layer cases, including:

- Malformed JSON.
- Missing required fields.
- Unknown paths and methods.
- Oversized `Content-Length`.
- Chunked request rejection.
- Oversized headers.
- Pipelining behavior.
- Health endpoint behavior.

The package's current hardening checks do not appear to cover the principal game-security risks identified in this review. Add tests for:

1. Missing, invalid, and wrong-seat credentials.
2. A Nord credential attempting Ember-only actions, and vice versa.
3. Forged board state, including modified resources, armies, ownership, and technology.
4. Unknown game IDs submitted to the move route.
5. Attempts to read hidden tile information from each seat.
6. GET polling and per-IP/per-game rate limits.
7. Concurrent moves against the same game.
8. Replayed or duplicated move requests.
9. AI/provider budget exhaustion behavior.

**Test execution note:** The Python files in the archive were parsed with Python's AST parser and no syntax errors were found. The application's tests and services were not executed as part of this review. A syntax parse is not a functional or security test.

---

## Recommended target architecture

The key architectural change is to make the server the only authority for game state.

```text
                  Browser / Player
                         |
             Seat credential + action
                         |
                         v
                Authenticated API
                         |
              Validate seat and action
                         |
                         v
              Canonical server game state
                         |
               Apply rules / resolve turn
                         |
                  Juno AI (if used)
                         |
                         v
               Persist canonical state
                         |
              Filter response by seat
                         |
                         v
                  Browser / Player
```

### Suggested implementation order

**Phase 1 — Close the trust-boundary gaps**
1. Stop accepting a replacement board state from the browser.
2. Make the server validate and apply actions against its stored position.
3. Reject unknown game IDs on the move route.
4. Add separate seat credentials and enforce them on reads and writes.

**Phase 2 — Protect multiplayer information and concurrency**
5. Return seat-filtered game-state responses.
6. Add per-game transaction locking or version/CAS protection.
7. Add idempotency handling for move submissions.

**Phase 3 — Harden public service operation**
8. Add GET, per-IP, and per-game rate limits.
9. Add bounded connection handling and reverse-proxy limits.
10. Configure an exact production CORS allowlist.
11. Add AI/provider usage budgets and monitoring.

**Phase 4 — Prove the controls**
12. Add regression tests for every finding in this review.
13. Run functional, concurrency, and abuse tests against a staging deployment.
14. Review the public deployment configuration separately.

---

## Deployment review limitation

The ZIP contains the application source and systemd service definitions, but it does not include the public VPS deployment configuration or an nginx configuration.

The README describes local service binding and Tailscale Serve usage. This source review therefore cannot certify the actual public deployment's:

- Firewall and exposed-port configuration.
- TLS termination and certificate handling.
- Reverse-proxy request and connection limits.
- Forwarded-header trust configuration.
- Public DNS and origin configuration.
- Runtime environment and secret permissions on the VPS.

Those items require a separate review of the actual deployment configuration.

---

## Bottom line

Pocket Conquest has a useful baseline of HTTP input hardening and systemd isolation. The most important remaining issue is architectural: the browser currently has too much authority over the game state, and the API does not distinguish player seats.

For a solo game against Juno, the immediate exposure is narrower, but server-authoritative state is still the right foundation. For genuine Nord-versus-Ember PvP, seat authentication, server-side fog filtering, and atomic turn processing should be treated as launch blockers.

**Recommended decision:** Do not expose the current implementation as a competitive public multiplayer service until PC-01 through PC-04 are resolved and regression-tested. Review the VPS/proxy configuration before treating the deployment as production-ready.
