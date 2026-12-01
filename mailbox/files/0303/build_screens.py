#!/usr/bin/env python3
"""0303: restructure pocket-conquest-page/index.html into screens.

Navigation/layout only: every existing element id is preserved, the game state
(S, ui) is untouched, and the hash becomes the router. Run against the worktree
copy of the 0299 page.
"""
import pathlib, sys

P = pathlib.Path(sys.argv[1])
src = P.read_text()

CSS = r"""
      /* 0303: screens. One .screen is visible at a time and the hash is the
         router (#/intro, #/menu, #/play, #/settings, #/docs, #/game), so the
         browser back button walks the box: lid -> menu -> play -> game. */
      .visuallyhidden {
        position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0;
        overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
      }
      .screenhead h1 { margin-top: 4px; }
      .lid {
        position: relative; margin: 10px 0 0; padding: 24px 20px 20px;
        background: linear-gradient(var(--panel), var(--panel-2));
        border: 1px solid var(--rule); border-radius: 14px;
        box-shadow: var(--card-shadow), 0 10px 26px rgba(60, 40, 18, .18);
        text-align: center;
      }
      .lid::after {
        content: ""; position: absolute; inset: 6px; pointer-events: none;
        border: 1px solid rgba(150, 120, 70, .32); border-radius: 10px;
      }
      .lid-kicker {
        margin: 0 0 2px; font-size: .72rem; text-transform: uppercase;
        letter-spacing: .16em; color: var(--ink-soft); font-weight: 700;
      }
      .lid h1 { font-size: 2.15rem; margin: 4px 0 6px; }
      .lid .sub { margin: 0 auto 10px; max-width: 34ch; }
      .lid-pitch { font-size: .95rem; line-height: 1.55; color: var(--ink-soft); margin: 10px auto 0; max-width: 40ch; }
      .lid-actions { display: grid; gap: 8px; margin: 18px auto 0; max-width: 320px; }
      .lid-foot { font-size: .78rem; color: var(--ink-soft); margin: 14px 0 0; letter-spacing: .02em; }
      .menu-grid, .oppgrid { display: grid; gap: 10px; margin: 12px 0; }
      .menu-card, .opp-card {
        display: block; width: 100%; text-align: left; cursor: pointer; font: inherit;
        background: linear-gradient(var(--panel), var(--panel-2));
        border: 1px solid var(--rule); border-radius: 10px; padding: 14px 16px;
        color: var(--ink); box-shadow: var(--card-shadow); min-height: 0;
      }
      .menu-card b, .opp-card b {
        display: block; font-family: "Marcellus", Georgia, serif; font-weight: 400;
        font-size: 1.15rem; letter-spacing: .03em; margin-bottom: 3px;
      }
      .menu-card span, .opp-card span { display: block; font-size: .9rem; color: var(--ink-soft); }
      .menu-card:active, .opp-card:active { transform: translateY(1px); }
      .opp-card[aria-pressed="true"] {
        border-color: var(--sel); box-shadow: 0 0 0 2px var(--sel) inset, var(--card-shadow);
      }
      .backrow { margin-top: 14px; }
      .docs h2 {
        font-family: "Marcellus", Georgia, serif; font-weight: 400; font-size: 1.2rem;
        margin: 18px 0 6px; letter-spacing: .03em;
      }
      .docs h2:first-of-type { margin-top: 4px; }
      .docs h3 {
        font-size: .82rem; text-transform: uppercase; letter-spacing: .08em;
        color: var(--ink-soft); margin: 14px 0 4px;
      }
      .docs p, .docs li { font-size: .95rem; line-height: 1.5; }
      .docs p { margin: 6px 0; }
      .docs ul { padding-left: 18px; margin: 6px 0; }
      .docs li { margin: 4px 0; }
      .docs table { width: 100%; border-collapse: collapse; margin: 8px 0; font-size: .9rem; }
      .docs th, .docs td { text-align: left; padding: 6px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
      .docs th { font-size: .72rem; text-transform: uppercase; letter-spacing: .06em; color: var(--ink-soft); }
      .docs code, .lid code { background: var(--panel-2); padding: 0 3px; border-radius: 3px; }
      .docs .paper { font-style: italic; color: var(--ink-soft); }
      @media (max-width: 430px) {
        .lid { padding: 18px 14px 16px; }
        .lid h1 { font-size: 1.8rem; }
        .wrap { padding: 8px 10px 32px; }
      }
"""

BODY = r"""    <div class="wrap">

      <!-- ================= Intro: the box lid ================= -->
      <section class="screen" id="screen-intro">
        <div class="lid">
          <p class="lid-kicker">A board game for two</p>
          <h1>Pocket Conquest<span class="crest" aria-hidden="true">&#9819;</span></h1>
          <p class="sub">Nordhold vs the Ember Court on a 7&times;7 field. Take Emberhold to win &mdash; lose Nordhold and it's over.</p>
          <p class="verline"><b>v1.1</b> &mdash; 7&times;7 field &middot; four towns with militia growth &middot; 3&ndash;4 treasures &middot; a 4-tech tree &middot; fog of war and barbarian camps</p>
          <p class="lid-pitch">Two capitals, four towns, seven hills, and a field of hidden camps. Build armies, march, and storm the enemy capital &mdash; against the computer, against Juno across the wire, or against a friend on the next phone.</p>
          <div class="lid-actions">
            <button class="btn primary big" id="introPlayBtn">Play</button>
            <button class="btn big hidden" id="introContinueBtn">Continue your game</button>
          </div>
          <p class="lid-foot">Dice, tokens, arithmetic &mdash; the same rules work on paper.</p>
        </div>
      </section>

      <!-- ================= Menu ================= -->
      <section class="screen hidden" id="screen-menu">
        <div class="screenhead">
          <h1>Menu</h1>
          <p class="sub">Pocket Conquest v1.1 &mdash; take the field, turn the dials, or read the rulebook.</p>
        </div>
        <div class="menu-grid">
          <button class="menu-card" id="menuPlayBtn"><b>Play</b><span>Choose an opponent and take the field.</span></button>
          <button class="menu-card" id="menuSettingsBtn"><b>Settings</b><span>The Juno game URL and your own agent endpoint.</span></button>
          <button class="menu-card" id="menuDocsBtn"><b>Docs</b><span>How to play &mdash; the whole rulebook.</span></button>
        </div>
        <div class="row backrow">
          <button class="btn" id="menuIntroBtn">Back to title</button>
          <button class="btn hidden" id="menuResumeBtn">Resume game</button>
        </div>
      </section>

      <!-- ================= Play: choose an opponent ================= -->
      <section class="screen hidden" id="screen-play">
        <div class="screenhead">
          <h1>Play</h1>
          <p class="sub">Pick who commands the Ember Court. Choosing an opponent opens the game &mdash; your current game stays as it is until you start a new one.</p>
        </div>
        <div class="oppgrid">
          <button class="opp-card" data-mode="computer" aria-pressed="true"><b>vs Computer</b><span>The built-in commander: builds every turn, funnels toward Nordhold, attacks when its stack is stronger.</span></button>
          <button class="opp-card" data-mode="juno" aria-pressed="false"><b>vs Juno</b><span>Async play: send your turn to the game API and come back for her reply.</span></button>
          <button class="opp-card" data-mode="friend" aria-pressed="false"><b>vs Friend</b><span>Two phones, share codes &mdash; each player takes their turn on their own device.</span></button>
          <button class="opp-card" data-mode="agent" aria-pressed="false"><b>vs Agent</b><span>Your own endpoint answers each Ember turn with a plan.</span></button>
        </div>

        <select id="modeSel" class="visuallyhidden" tabindex="-1" aria-hidden="true">
          <option value="computer">Computer &mdash; built-in, plays right away</option>
          <option value="agent">Agent &mdash; your own endpoint URL</option>
          <option value="juno">Juno &mdash; async, replies later</option>
          <option value="friend">Friend &mdash; share codes, each on their own phone</option>
        </select>

        <div id="mode-computer" class="panel modepane">
          <h3>Computer</h3>
          <p>The built-in Ember Court commander: builds every turn, funnels toward Nordhold, and attacks when its stack is stronger. No endpoint, no waiting.</p>
        </div>

        <div id="mode-agent" class="panel modepane hidden">
          <h3>Agent</h3>
          <p><b>Not the Juno game.</b> This is for a custom endpoint you run yourself &mdash; its address lives in <a href="#/settings">Settings</a>.</p>
          <p>On Ember's turn the page POSTs the full game state, both gold totals, and the legal builds/moves. The endpoint answers with a turn plan. If the address is empty, unreachable, times out (30s), or returns nothing legal, the built-in computer plays the turn instead.</p>
        </div>

        <div id="mode-juno" class="panel modepane hidden">
          <h3>Juno</h3>
          <p>Async play against Juno. The game URL lives in <a href="#/settings">Settings</a> and is already filled in &mdash; <code>https://home.tail2bff3f.ts.net/pocket-conquest</code>.</p>
          <p><b>How to start:</b> 1) tap <b>Start Juno game</b> below. 2) Play your turn, then tap <b>End turn</b> to send it. Without step 1 the page falls back to the computer.</p>
          <div class="row">
            <button class="btn nordb" id="junoStartBtn">Start Juno game</button>
            <button class="btn hidden" id="junoFallbackBtn">Let the computer play Ember's turn</button>
          </div>
          <div class="statusline" id="junoStatus"></div>
        </div>

        <div class="row backrow"><button class="btn" id="playBackBtn">Back to menu</button></div>
      </section>

      <!-- ================= Settings ================= -->
      <section class="screen hidden" id="screen-settings">
        <div class="screenhead">
          <h1>Settings</h1>
          <p class="sub">Endpoints only &mdash; the game itself needs no configuration.</p>
        </div>

        <div class="panel">
          <h3>Juno game API</h3>
          <label class="flabel" for="junoUrl">Juno game API base URL &mdash; this is the game URL</label>
          <input type="url" id="junoUrl" value="https://home.tail2bff3f.ts.net/pocket-conquest" placeholder="https://home.tail2bff3f.ts.net/pocket-conquest" autocomplete="off" />
          <p><b>Looking for the game URL?</b> It goes <b>here</b>, not in the agent box. The Juno address is already filled in: <code>https://home.tail2bff3f.ts.net/pocket-conquest</code>. Start the game from <a href="#/play">Play &rarr; vs Juno</a>.</p>
          <p>Async play: your finished turn is POSTed to the game API, and the finished state in that reply is applied right away. If the reply carries no finished state, the page polls the game JSON until Juno's reply lands. If the address is unreachable, nothing is sent and the page will say so; switch to Computer to keep playing.</p>
        </div>

        <div class="panel">
          <h3>Custom agent</h3>
          <label class="flabel" for="agentUrl">Agent endpoint URL</label>
          <input type="url" id="agentUrl" placeholder="https://&hellip;/pocket-move" autocomplete="off" />
          <p><b>Not the Juno game.</b> This box is only for a custom agent endpoint you run yourself. On Ember's turn the page POSTs the full game state, both gold totals, and the legal builds/moves.</p>
          <details class="rules">
            <summary>Turn plan format</summary>
            <pre>{ "builds": [ { "tile": "E1", "count": 2 } ],
  "moves":  [ { "from": "E1", "to": "E2", "count": 3,
                "support": "F1" } ] }</pre>
            <p><code>support</code> is optional &mdash; that adjacent friendly stack joins the assault, lending all its ready armies every round, and stays put. An assault from a plan presses on while it outnumbers the defenders, then breaks off. Illegal entries are skipped.</p>
          </details>
        </div>

        <p class="lid-foot" style="text-align:left">Both addresses are kept for as long as this page is open &mdash; unchanged from before this restructure.</p>
        <div class="row backrow"><button class="btn" id="settingsBackBtn">Back to menu</button></div>
      </section>

      <!-- ================= Docs: the rulebook ================= -->
      <section class="screen hidden" id="screen-docs">
        <div class="screenhead">
          <h1>How to play</h1>
          <p class="sub">Pocket Conquest v1.1 &mdash; the whole rulebook. Everything here works with dice, tokens and simple arithmetic, so the same game plays on paper.</p>
        </div>
        <div class="panel docs">
          <h2>The board</h2>
          <p>A 7&times;7 grid, columns A&ndash;G and rows 1&ndash;7, 49 tiles. Every tile is orthogonal to its neighbours &mdash; no diagonals. A v1.0 share code still loads its 6&times;5 board unchanged.</p>
          <ul>
            <li><b>Capitals</b> &mdash; Nordhold and Emberhold. One starts in rows 1&ndash;2, the other in rows 6&ndash;7, at least five Manhattan steps apart and never on a hill. A capital pays 5 gold, and holding the enemy capital wins the game at once.</li>
            <li><b>Hills</b> &mdash; seven fixed hills (B1, C2, D4, F1, A5, D6, G3 on the fixed board). They are passable; a defender on a hill adds +1 to every assault round.</li>
            <li><b>Towns</b> &mdash; Northford (militia 1), Crossroads (militia 2), Southmere (militia 1), Millbrook (militia 1). A town pays 4 gold to its owner, and its militia defends before any stack does.</li>
            <li><b>Plains</b> &mdash; everything else: 2 gold.</li>
          </ul>
          <p>A new game gives each side its own capital with 3 armies and 10 gold. Nordhold moves first.</p>

          <h2>Income and building</h2>
          <ul>
            <li>At the end of your turn you collect gold: capital 5, each town you own 4, every other tile you own 2 &mdash; including tiles you have left empty.</li>
            <li>Building costs 5 gold per army, only at your capital or at a town you own. A town captured this turn cannot build until next turn.</li>
            <li>Armies raised this turn cannot move this turn &mdash; only the newly raised ones: a stack of 3 that builds 1 may still move 3 of its 4.</li>
          </ul>

          <h2>Moving</h2>
          <ul>
            <li>A stack moves one tile orthogonally, and any part of it may be left behind (splitting is allowed).</li>
            <li>Moving onto an empty or friendly tile claims it. A tile keeps its owner until somebody takes it: territory is sticky, even after your last army walks off.</li>
            <li>A stack that has moved or fought cannot move again that turn.</li>
            <li><b>Logistics</b> (tech) lets a stack move two tiles along an unblocked path. That stack cannot attack that turn, and cannot move through a tile that would fight.</li>
          </ul>

          <h2>Combat &mdash; the assault</h2>
          <p>An assault is fought in rounds. Each round:</p>
          <ul>
            <li>attacker total = attacking armies + 1d6 (+2 with an attack relic held on the attacking tile) (+1 with Smithing)</li>
            <li>defender total = defending armies + 1d6 (+1 on a hill) (+2 with a defense relic on the defended tile) (+1 with Fortification)</li>
          </ul>
          <p>The higher total wins the round; a tie goes to the defender. The loser loses 1 army plus 1 more for every 3 points of margin &mdash; margin 1&ndash;2: 1 army, 3&ndash;5: 2, 6&ndash;8: 3, and so on. The winner loses nothing, so a big stack routs a small one fast.</p>
          <p>Rounds repeat until one side is wiped out or the attacker breaks off. A stack keeps fighting only while its remaining armies are strictly greater than the defenders'; otherwise it stops where it is, marked moved, with its losses. A tile falls only when its defenders reach 0; the surviving attackers then move in. The assault is the stack's one action for the turn either way.</p>
          <h3>Combined assault</h3>
          <p>A friendly stack adjacent to the target may join: it adds its armies to every round, stays where it is, and takes losses after the main stack. Both stacks are spent for the turn.</p>
          <h3>Towns</h3>
          <p>A town with militia fights with its militia, not with the owner's stack. A neutral town is defended by its militia alone; taking it leaves you owning the town with 0 militia, and it regrows under town growth.</p>

          <h2>Treasures and relics</h2>
          <p>3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game), at least two tiles from every capital and town, and only one kind of hidden content per tile. Move onto a treasure tile to claim it.</p>
          <ul>
            <li><b>Gold cache</b> &mdash; the first stack to move onto the tile gains 10 gold; the cache is then gone and the tile is an ordinary owned plain.</li>
            <li><b>Reinforcements</b> &mdash; the first stack to move onto the tile gains 3 armies; then gone.</li>
            <li><b>Relic</b> &mdash; stays on its tile and belongs to the tile's owner: an attack relic adds +2 when its holder attacks from that tile, a defense relic adds +2 when its holder defends it. Taking the tile takes the relic with it.</li>
          </ul>

          <h2>The tech tree</h2>
          <p>Four flat techs, no prerequisites. At most one research per turn, at any point during your own turn before you end it &mdash; after moving or building is fine. The cost is paid at once, and both sides may research.</p>
          <table>
            <thead><tr><th>Tech</th><th>Cost</th><th>Effect</th></tr></thead>
            <tbody>
              <tr><td>Smithing</td><td>10 gold</td><td>+1 on every assault round your stacks attack.</td></tr>
              <tr><td>Fortification</td><td>10 gold</td><td>+1 on every assault round your stacks defend.</td></tr>
              <tr><td>Logistics</td><td>15 gold</td><td>Your stacks may move 2 tiles (but then may not attack).</td></tr>
              <tr><td>Banking</td><td>15 gold</td><td>Each town you own pays 5 instead of 4.</td></tr>
            </tbody>
          </table>
          <p>Tech bonuses add to relic bonuses: a held attack relic and Smithing is +3 on that tile. <span class="paper">On paper, keep a token per tech beside your gold.</span></p>

          <h2>Fog of war</h2>
          <ul>
            <li><b>Face-down at start:</b> every town, every treasure (and the tile that holds it) and every barbarian camp. <b>Face-up from the start:</b> capitals, hills and plains.</li>
            <li><b>Setup reveal:</b> every capital and every tile adjacent to it is revealed to both sides before the first turn, so neither side starts blind.</li>
            <li><b>Reveal rule:</b> when one of your stacks stands on a tile or moves adjacent to it, flip that tile face-up. It stays revealed for the rest of the game. <span class="paper">On paper: turn the token over and leave it turned.</span></li>
            <li>Hidden contents are never shown to the other side until revealed &mdash; you may see that a tile is face-down, never what is under it. Moving a stack onto a face-down tile flips it as you arrive (and may start an assault).</li>
          </ul>

          <h2>Barbarians</h2>
          <ul>
            <li>Three camps sit face-down on plain tiles, each starting with <b>2 barbarian armies</b>. A camp is revealed exactly like any other hidden tile: when a player stack moves adjacent to it.</li>
            <li><b>After each player's turn ends</b>, every <i>revealed</i> barbarian stack moves one tile toward the nearest player stack or town. Orthogonal only. If two targets are equally near it takes the one with the lowest tile name (A1 before A2); ties between two equally good steps go to the lower tile name too.</li>
            <li>If the stack enters a tile holding a player stack it attacks as the attacker under the assault rules; if it enters a town it attacks the town's militia the same way.</li>
            <li>If barbarians wipe out a town's militia they <b>occupy</b> the town: it pays no income to anyone until a player stack destroys the occupying barbarians. Then the town is normal again with 0 militia and regrows.</li>
            <li>Destroying a camp's stack <b>clears the camp</b>: the tile becomes an ordinary plain and can be claimed by walking in.</li>
            <li>Barbarian stacks never build, never research, never take income, and never move onto a capital tile. They do not fight one another.</li>
          </ul>

          <h2>Town growth</h2>
          <p>At the start of every third turn (turns 3, 6, 9 &hellip;) each town on the board gains 1 militia, up to a maximum of 4 &mdash; owned or neutral. <span class="paper">On paper: add a token, or turn a die to show the militia.</span></p>

          <h2>Winning</h2>
          <p>Occupy the enemy capital with any stack and you win immediately. There is no other ending.</p>

          <h2>Turn order</h2>
          <p>1. Do your turn's actions in any order: research (optional, at most one, any time before you end the turn), build at your capital or an owned town, and move stacks and fight assaults.</p>
          <p>2. End your turn: collect income, then revealed barbarian stacks move, then the other side begins.</p>
        </div>
        <div class="row backrow"><button class="btn" id="docsBackBtn">Back to menu</button></div>
      </section>

      <!-- ================= Game ================= -->
      <section class="screen hidden" id="screen-game">
        <div class="screenhead">
          <h1>Pocket Conquest<span class="crest" aria-hidden="true">&#9819;</span></h1>
          <p class="verline" id="verLine"><b>v1.1</b> &mdash; 7&times;7 field &middot; four towns with militia growth &middot; 3&ndash;4 treasures &middot; a 4-tech tree &middot; fog of war and barbarian camps</p>
        </div>

        <div class="score" id="scoreboard"></div>
        <div class="techbar" id="techBar"></div>

        <div class="board-frame">
          <div class="colheads" id="colheads"></div>
          <div class="board" id="board"></div>
          <div class="legend">
            <span><b>&#9650;</b> hills &mdash; defender +1</span>
            <span><b>&#8962;</b> town &mdash; 4 gold</span>
            <span><b>&#9733;</b> capital &mdash; 5 gold</span>
            <span><b style="color:#f4cf7a">&#9670;</b> treasure &mdash; gold, armies, or a +2 relic</span>
            <span>other tiles &mdash; 2 gold</span>
            <span><span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--reach)"></span> ready to move</span>
            <span><b style="color:#e8dcc4">?</b> unrevealed &mdash; move a stack adjacent to flip it</span>
            <span><b style="color:#ffd0c4">b2</b> barbarians &mdash; 2 armies, hidden camp until revealed</span>
          </div>
        </div>

        <div id="banner"></div>

        <div class="panel" id="selPanel"></div>

        <div class="panel hidden attackbar" id="attackPanel"></div>

        <!-- Friend mode: the share-code swap. Shown by the mode handler. -->
        <div id="mode-friend" class="panel modepane hidden">
          <h3>Share codes &mdash; Friend mode</h3>
          <p>Each player on their own phone. Play your turn, tap <b>End turn</b>, then send the code it gives you to your opponent. They paste it here, take their turn, and send a code back.</p>
          <label class="flabel" for="friendIn">Paste a game code from your opponent</label>
          <textarea id="friendIn" placeholder="PC1.&hellip; or PC3.&hellip;"></textarea>
          <div class="row">
            <button class="btn nordb" id="friendLoadBtn">Load code &amp; take my turn</button>
          </div>
          <div class="statusline" id="friendStatus"></div>
          <label class="flabel" for="friendOut">Your code to send (after you end your turn)</label>
          <textarea id="friendOut" readonly placeholder="Your code appears here after you end your turn."></textarea>
          <div class="row">
            <button class="btn" id="friendCopyBtn">Copy code</button>
          </div>
        </div>

        <div class="panel" id="turnPanel">
          <div class="row">
            <button class="btn primary big" id="endTurnBtn">End turn</button>
          </div>
          <div class="row">
            <button class="btn" id="newGameBtn">New game</button>
            <button class="btn" id="gameMenuBtn">Menu</button>
            <span id="newGameHint" style="font-size:.85rem;color:var(--ink-soft)"></span>
          </div>
        </div>

        <div class="panel">
          <h3>War log</h3>
          <div class="log" id="log"></div>
        </div>
      </section>
    </div>
"""

ROUTER = r"""
/* ============ Screens (0303): hash routing ============
   Navigation and layout only. The game state lives in S and ui exactly as
   before, so hiding a screen cannot lose it: a Juno game awaiting a reply, a
   friend game with a loaded code, and the settings fields all survive a trip
   to the menu, settings or docs and back. */
var ROUTES = ["intro", "menu", "play", "settings", "docs", "game"];
function routeOf() {
  var h = (location.hash || "").replace(/^#\/?/, "").split("?")[0];
  return ROUTES.indexOf(h) >= 0 ? h : "intro";
}
function markModePanes() {
  var panes = document.querySelectorAll(".modepane");
  for (var i = 0; i < panes.length; i++) panes[i].classList.add("hidden");
  var cur = $("mode-" + ui.mode);
  if (cur) cur.classList.remove("hidden");
}
function syncChrome(name) {
  var started = !!ui.started;
  $("introContinueBtn").classList.toggle("hidden", !started);
  $("menuResumeBtn").classList.toggle("hidden", !started);
  var cards = document.querySelectorAll(".opp-card");
  for (var i = 0; i < cards.length; i++) {
    cards[i].setAttribute("aria-pressed", cards[i].getAttribute("data-mode") === ui.mode ? "true" : "false");
  }
  var sel = $("modeSel");
  if (sel) sel.value = ui.mode;
}
function showScreen(name) {
  for (var i = 0; i < ROUTES.length; i++) {
    var el = $("screen-" + ROUTES[i]);
    if (el) el.classList.toggle("hidden", ROUTES[i] !== name);
  }
  if (name === "game") {
    ui.started = true;
    render();
  }
  syncChrome(name);
}
function nav(name) {
  var target = "#/" + name;
  if (location.hash === target) showScreen(name);
  else location.hash = target;
}
function pickMode(mode) {
  var sel = $("modeSel");
  var changed = sel.value !== mode;
  sel.value = mode;
  if (changed) {
    sel.dispatchEvent(new Event("change"));
  } else {
    ui.mode = mode;
    markModePanes();
    render();
  }
  ui.started = true;
  nav("game");
}
(function bindScreens() {
  var pairs = [
    ["introPlayBtn", "menu"], ["introContinueBtn", "game"],
    ["menuPlayBtn", "play"], ["menuSettingsBtn", "settings"], ["menuDocsBtn", "docs"],
    ["menuResumeBtn", "game"], ["menuIntroBtn", "intro"],
    ["playBackBtn", "menu"], ["settingsBackBtn", "menu"], ["docsBackBtn", "menu"],
    ["gameMenuBtn", "menu"]
  ];
  for (var i = 0; i < pairs.length; i++) {
    (function (btn, dest) {
      var el = $(btn);
      if (el) el.addEventListener("click", function () { nav(dest); });
    })(pairs[i][0], pairs[i][1]);
  }
  var cards = document.querySelectorAll(".opp-card");
  for (var j = 0; j < cards.length; j++) {
    (function (card) {
      card.addEventListener("click", function () { pickMode(card.getAttribute("data-mode")); });
    })(cards[j]);
  }
  // Starting a Juno game is a pre-game action: drop straight into the board.
  $("junoStartBtn").addEventListener("click", function () { ui.started = true; nav("game"); });
  window.addEventListener("hashchange", function () { showScreen(routeOf()); });
})();
function bootScreens() {
  var code = "";
  try { code = new URLSearchParams(location.search).get("code") || ""; } catch (e) { code = ""; }
  if (!code) {
    var m = /(?:^|[?&#])code=([^&]+)/.exec(location.hash || "");
    if (m) { try { code = decodeURIComponent(m[1]); } catch (e) { code = m[1]; } }
  }
  if (code) {
    try {
      S = decodeState(code);
      ui.mode = "friend";
      $("friendStatus").textContent = "Share link loaded. " + SIDE_NAME[S.turn] + " to move, on this phone.";
      $("friendStatus").className = "statusline ok";
      markModePanes();
      ui.started = true;
      // Drop the code from the URL so a reload does not re-import a stale game.
      try { history.replaceState(null, "", location.pathname + "#/game"); } catch (e) { location.hash = "#/game"; }
      showScreen("game");
      return;
    } catch (err) {
      $("friendStatus").textContent = err.message;
      $("friendStatus").className = "statusline err";
      try { history.replaceState(null, "", location.pathname + "#/play"); } catch (e2) { location.hash = "#/play"; }
      showScreen("play");
      return;
    }
  }
  showScreen(routeOf());
}
"""

# ---- 1. CSS -----------------------------------------------------------------
anchor = "    </style>\n  </head>"
assert src.count(anchor) == 1
src = src.replace(anchor, CSS + anchor)

# ---- 2. body ----------------------------------------------------------------
start = src.index('    <div class="wrap">')
end = src.index('<script>\n"use strict";', start)
# keep the newline before <script>
old = src[start:end]
assert "id=\"scoreboard\"" in old and "id=\"modeSel\"" in old
src = src[:start] + BODY + "\n" + src[end:]

# ---- 3. ui.started ----------------------------------------------------------
a_ui = '  newGameArmed: false\n};'
assert src.count(a_ui) == 1
src = src.replace(a_ui, '  newGameArmed: false,\n  started: false      // 0303: has the player entered a game on this page load?\n};')

# ---- 4. router --------------------------------------------------------------
a_init = 'S = newState();\nlogLine("note", "New game.'
assert src.count(a_init) == 1
src = src.replace(a_init, ROUTER + "\n" + a_init)
a_boot = 'logLine("note", "New game. Nordhold and the Ember Court each start with 3 armies and 10 gold. Nordhold moves first.");\nrender();\n</script>'
assert src.count(a_boot) == 1
src = src.replace(a_boot, a_boot.replace("\nrender();\n</script>", "\nrender();\nbootScreens();\n</script>"))

P.write_text(src)
print("wrote", P, len(src), "bytes")
