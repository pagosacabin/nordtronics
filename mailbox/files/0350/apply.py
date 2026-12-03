import io, re, sys, hashlib

P = '/home/astroboy/cabin-play/pocket-conquest-page/index.html'
src = open(P, encoding='utf-8').read()
orig = src

# ---------- 1. extract the existing docs body (verbatim) ----------
start_marker = '        <div class="panel docs">\n'
end_marker = '        <div class="row backrow"><button class="btn" id="docsBackBtn">Back to menu</button></div>'
i = src.index(start_marker) + len(start_marker)
j = src.index(end_marker)
OLD_DOCS = src[i:j]
assert OLD_DOCS.startswith('          <h2>The board</h2>'), OLD_DOCS[:80]
assert OLD_DOCS.endswith('        </div>\n'), repr(OLD_DOCS[-40:])
OLD_DOCS = OLD_DOCS[:-len('        </div>\n')]
assert OLD_DOCS.rstrip().endswith('</p>'), repr(OLD_DOCS[-60:])
print('old docs chars:', len(OLD_DOCS))

# ---------- 2. new docs panel: four tiers ----------
NEW_DOCS = '''          <details class="tier" id="tier-quickstart" open>
            <summary><span class="tier-kicker">Tier 1</span> Quick Start</summary>
            <div class="quickstart">
              <p><b>Take the enemy capital</b> with any stack and you win. That is the whole game.</p>
              <ol>
                <li><b>Collect gold.</b> Your capital pays 5, each town you own pays 4, every other tile you own pays 2.</li>
                <li><b>Build armies</b> at your capital or at a town you own &mdash; 5 gold each.</li>
                <li><b>Move.</b> A stack moves one tile up, down, left or right, and may split.</li>
                <li><b>Fight</b> by moving onto an enemy. Each side rolls a die and adds its armies; the higher total wins, a tie goes to the defender.</li>
                <li><b>Winning a round</b> costs the loser 1 army, plus 1 more for every 3 points of margin.</li>
              </ol>
              <p>Every army moves once a turn; armies that move or fight are spent until your next turn. Towns pay gold every turn they are yours &mdash; own a few and you can out-build anyone.</p>
            </div>
          </details>

          <details class="tier" id="tier-basic">
            <summary><span class="tier-kicker">Tier 2</span> Basic Rules</summary>
            <h3>Setup</h3>
            <ul>
              <li>A 7&times;7 board, 49 tiles, orthogonal neighbours only. Each side starts with a capital: Frosthold for Nordhold, Emberhold for the Ember Court.</li>
              <li>Nordhold moves first. On the 7&times;7 board Emberhold starts with 4 armies at its capital to Nordhold's 3 &mdash; the second player's compensation. Both sides start with 10 gold.</li>
              <li>Towns begin neutral, face-down under fog, and are defended by their militia.</li>
            </ul>
            <h3>Turn order</h3>
            <ol>
              <li>Do any of these, in any order: research (at most one tech per turn), build at your capital or an owned town, move stacks and fight assaults.</li>
              <li>End your turn: collect income, then revealed barbarians move, then the other side begins.</li>
            </ol>
            <h3>Income and building</h3>
            <ul>
              <li>Income at the end of your turn: capital 5, each town you own 4, every other tile you own 2 &mdash; including tiles you have left empty.</li>
              <li>An army costs 5 gold and can only be built at your capital or at a town you own. A town captured this turn cannot build until next turn.</li>
              <li>Newly raised armies cannot move on the turn they are built.</li>
            </ul>
            <h3>Moving</h3>
            <ul>
              <li>A stack moves one tile orthogonally; any part of it may be left behind.</li>
              <li>Moving onto an empty or friendly tile claims it. Territory is sticky: a tile stays yours until somebody takes it.</li>
              <li>Each army moves once per turn. An army that has moved or fought is spent until the end of the turn.</li>
            </ul>
            <h3>Fighting</h3>
            <ul>
              <li>Each round: attacker total = armies + 1d6; defender total = armies + 1d6, with +1 for a hill, +1 for Fortification and +2 for a defense relic.</li>
              <li>The higher total wins and a tie goes to the defender. The loser loses 1 army plus 1 more per 3 points of margin; the winner loses nothing.</li>
              <li>Rounds repeat until one side is wiped out or the attacker breaks off. A tile falls when its defenders reach 0.</li>
              <li>Towns and capitals defend with their garrison: militia for a town, the stack for a capital.</li>
            </ul>
            <h3>Winning</h3>
            <p>Occupy the enemy capital with any stack and you win at once. There is no other ending.</p>
          </details>

          <details class="tier" id="tier-advanced">
            <summary><span class="tier-kicker">Tier 3</span> Advanced Mechanics</summary>
            <h3>Fog of war and scouting</h3>
            <ul>
              <li>Towns, treasures, barbarian camps and the enemy capital start face-down. Your own capital, its neighbours, hills and plains are face-up.</li>
              <li>Move a stack onto or adjacent to a tile and it flips face-up for the rest of the game. That is scouting: you learn a tile by walking next to it.</li>
              <li>Fog can be switched off in Settings; with fog off the whole field is face-up for both sides, and the computer sees exactly what you see.</li>
            </ul>
            <h3>Barbarian camps</h3>
            <ul>
              <li>Three camps sit face-down on plain tiles, each with 2 barbarian armies, hidden until revealed.</li>
              <li>After each player's turn, every revealed barbarian stack moves one tile toward the nearest player stack or town. Destroying one clears the camp.</li>
            </ul>
            <h3>Treasures</h3>
            <ul>
              <li>Move onto a treasure tile to claim it: a gold cache (10 gold, then gone), reinforcements (3 armies, then gone), or a relic.</li>
              <li>A relic stays on its tile and belongs to the tile's owner: +2 on attack from that tile, or +2 on defence of it.</li>
            </ul>
            <h3>Town growth</h3>
            <p>At the start of every third turn (3, 6, 9 &hellip;) each town gains 1 militia, up to 4 &mdash; owned or neutral, but never a town occupied by barbarians.</p>
            <h3>Research: six techs</h3>
            <p>One research per turn, at any point during your own turn. The cost is paid at once.</p>
            <table>
              <thead><tr><th>Tech</th><th>Cost</th><th>Effect</th></tr></thead>
              <tbody>
                <tr><td>Smithing</td><td>10</td><td>+1 on every assault round you attack.</td></tr>
                <tr><td>Fortification</td><td>10</td><td>+1 on every assault round you defend.</td></tr>
                <tr><td>Logistics</td><td>15</td><td>Move 2 tiles along an unblocked path; that stack cannot attack that turn.</td></tr>
                <tr><td>Banking</td><td>15</td><td>Each town you own pays 5 instead of 4.</td></tr>
                <tr><td>Siege</td><td>10</td><td>+2 on every assault round against a town or capital.</td></tr>
                <tr><td>Cartography</td><td>10</td><td>Reveal the foe capital and all fixed terrain: towns, camps, treasures. Never the enemy armies.</td></tr>
              </tbody>
            </table>
            <h3>Playing a friend</h3>
            <ul>
              <li><b>Join link</b> &mdash; the host creates an online game and shares its link; the guest opens it to take the Ember Court.</li>
              <li><b>Share codes</b> &mdash; with no server at all, each player pastes the other's code to hand the turn across.</li>
            </ul>
            <p class="paper">On paper: dice, tokens for armies, gold and militia, and a token per tech. Every rule here is playable with arithmetic.</p>
          </details>

          <details class="tier" id="tier-complete">
            <summary><span class="tier-kicker">Tier 4</span> Complete Rulebook</summary>
''' + OLD_DOCS + '''          </details>
        </div>
'''

src = src[:i] + NEW_DOCS + src[j:]

# ---------- 3. CSS ----------
css_anchor = '      .backrow { margin-top: 14px; }\n'
assert src.count(css_anchor) == 1
CSS = '''      /* 0350: the rulebook is tiered — each tier is a details block so the page
         opens on the 60-second version and the reference text stays one tap away.
         The Complete tier keeps the pre-existing documentation verbatim. */
      .docs .tier { border-top: 1px solid var(--rule); padding: 2px 0 10px; }
      .docs .tier:first-of-type { border-top: 0; }
      .docs .tier > summary {
        cursor: pointer; list-style: none; padding: 10px 2px 8px; display: flex;
        align-items: baseline; gap: 8px; font-family: "Marcellus", Georgia, serif;
        font-size: 1.2rem; letter-spacing: .03em;
      }
      .docs .tier > summary::-webkit-details-marker { display: none; }
      .docs .tier > summary::after {
        content: "\\25BE"; margin-left: auto; font-size: .8rem; color: var(--ink-soft);
        transition: transform .12s ease;
      }
      .docs .tier[open] > summary::after { transform: rotate(180deg); }
      .docs .tier > summary .tier-kicker {
        font-size: .66rem; letter-spacing: .14em; text-transform: uppercase;
        color: var(--ink-soft); font-weight: 700;
      }
      .docs .quickstart p { font-size: 1rem; }
      .docs .quickstart ol { padding-left: 20px; margin: 6px 0; }
      .docs .quickstart li { margin: 5px 0; font-size: 1rem; }
      /* 0350: the four modes are not equally approachable — Computer leads,
         Agent is the quietest. */
      .opp-card[data-mode="computer"] { padding: 18px; border-color: rgba(200, 164, 90, .78); }
      .opp-card[data-mode="computer"] b { font-size: 1.32rem; }
      .opp-card[data-mode="friend"] b { font-size: 1.14rem; }
      .opp-card[data-mode="juno"] b { font-size: 1.05rem; }
      .opp-card[data-mode="agent"] { background: var(--panel); opacity: .84; }
      .opp-card[data-mode="agent"] b { font-size: .98rem; color: var(--ink-soft); }
      .menu-tagline {
        margin: 10px auto 0; max-width: 32ch; font-size: .82rem; line-height: 1.5;
        color: rgba(236, 222, 198, .72); letter-spacing: .02em; text-align: center;
      }
'''
src = src.replace(css_anchor, CSS + css_anchor, 1)

# ---------- 4. intro tagline under the menu buttons ----------
nav_end = '''              <button type="button" class="splash-btn" id="introDocsBtn">How to Play</button>
            </nav>
'''
assert src.count(nav_end) == 1
src = src.replace(nav_end, nav_end + '''
            <p class="menu-tagline">Build your kingdom. Discover hidden treasures. Command your armies. Conquer the crown.</p>
''', 1)

# ---------- 5. mode cards: verbatim descriptions, order Computer -> Friend -> Juno -> Agent ----------
old_cards = '''          <button class="opp-card" data-mode="computer" aria-pressed="true"><b>vs Computer</b><span>The built-in commander: builds every turn, funnels toward Nordhold, attacks when its stack is stronger.</span></button>
          <button class="opp-card" data-mode="juno" aria-pressed="false"><b>vs Juno</b><span>Async play: send your turn to the game API and come back for her reply.</span></button>
          <button class="opp-card" data-mode="friend" aria-pressed="false"><b>vs Friend</b><span>Two phones, share codes &mdash; each player takes their turn on their own device.</span></button>
          <button class="opp-card" data-mode="agent" aria-pressed="false"><b>vs Agent</b><span>Your own endpoint answers each Ember turn with a plan.</span></button>
'''
assert src.count(old_cards) == 1
new_cards = '''          <button class="opp-card" data-mode="computer" aria-pressed="true"><b>vs Computer</b><span>Play immediately.</span></button>
          <button class="opp-card" data-mode="friend" aria-pressed="false"><b>vs Friend</b><span>Pass-and-play through share codes.</span></button>
          <button class="opp-card" data-mode="juno" aria-pressed="false"><b>vs Juno</b><span>Play against your online AI opponent.</span></button>
          <button class="opp-card" data-mode="agent" aria-pressed="false"><b>vs Agent</b><span>Connect your own AI.</span></button>
'''
src = src.replace(old_cards, new_cards, 1)

# ---------- 6. Agent pane: technical text behind a collapsed expandable ----------
old_agent = '''        <div id="mode-agent" class="panel modepane hidden">
          <h3>Agent</h3>
          <p><b>Not the Juno game.</b> This is for a custom endpoint you run yourself &mdash; its address lives in <a href="#/settings">Settings</a>.</p>
          <p>On Ember's turn the page POSTs Ember's view of the game state — with fog applied, so a face-down tile carries only its terrain, never its hidden contents or enemy armies — plus both gold totals and the legal builds/moves. The endpoint answers with a turn plan. If the address is empty, unreachable, times out (30s), or returns nothing legal, the built-in computer plays the turn instead.</p>
        </div>
'''
assert src.count(old_agent) == 1
new_agent = '''        <div id="mode-agent" class="panel modepane hidden">
          <h3>Agent</h3>
          <p>Connect your own AI: a custom endpoint you run yourself plays the Ember Court.</p>
          <p>Its address lives in <a href="#/settings">Settings</a> &mdash; that is not the Juno game.</p>
          <details class="rules">
            <summary>How the connection works</summary>
            <p>On Ember's turn the page POSTs Ember's view of the game state — with fog applied, so a face-down tile carries only its terrain, never its hidden contents or enemy armies — plus both gold totals and the legal builds/moves. The endpoint answers with a turn plan. If the address is empty, unreachable, times out (30s), or returns nothing legal, the built-in computer plays the turn instead.</p>
          </details>
        </div>
'''
src = src.replace(old_agent, new_agent, 1)

open(P, 'w', encoding='utf-8').write(src)
print('old bytes', len(orig), '-> new bytes', len(src))
print('old docs body preserved:', OLD_DOCS in src)
print('sha new file', hashlib.md5(src.encode()).hexdigest())
