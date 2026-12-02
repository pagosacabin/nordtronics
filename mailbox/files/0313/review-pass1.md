**Findings**

The diff introduces several presentation‑only changes intended to resolve the dark‑theme contrast problems reported for the Pocket Conquest page:

- Adds `--gold-ink` and `--danger-ink` text‑safe colour variables and points small gold/danger text to them.  
- Re‑tints the page’s paper halo in the dark scheme (a very faint warm radial gradient replaces the un‑overridden 55 % white wash).  
- Gives the Nordhold panel a dark‑steel ground with light ink, mirroring the Ember Court panel.  
- Raises the splash credit alpha from 0.78 to 0.97, improving its ratio over the painting.  
- Moves the “techs” line onto its own paper strip with `position: relative; z-index: 61;`, padding, and a background/border that lifts it above the capital‑fall overlay.  
- Adjusts colours for `.techbar .techown.none`, `.techbar .tresearch .tlabel .tmark`, `.techbar .techbtn .cost` and `.techbar .techbtn .short` to use the new ink variables.

All provided measurement tables show that, after the fix, every text box meets the 3:1 WCAG contrast threshold in both dark and light schemes, with `below3=0` across splash, HUD, board, and both capital‑fall screens. The light‑scheme minima are not worse than the 0310 baseline (splash 3.39, board 3.53, falls 4.69/4.03). The diff is purely presentation‑level; no rules, engine, bridge, art or movement semantics are altered.

No selector or line in the diff was found to be incorrect or to cause a contrast failure; every change supports the stated criteria and the improved measurement results.

**Verdict: SHIP**

---
model: nvidia/nemotron-3.5-lightning-30b-a3b usage: {'prompt_tokens': 3830, 'completion_tokens': 7975, 'total_tokens': 11805, 'prompt_tokens_details': {'cached_tokens': 2112}, 'completion_tokens_details': {'reasoning_tokens': 7562}}
