() => {
  S = newState(); S.fogOn = true; S.turn = 'nord'; S.ply = 4; S.winner = null;
  ui.started = true; ui.mode = 'friend'; ui.localSide = 'nord'; ui.assault = null; ui.sel = null;
  setDrama(true); render();
  var ids = Object.keys(S.tiles).filter(function (id) { return /^[A-G][1-7]$/.test(id); });
  var hiddenT = null, seenT = null;
  ids.forEach(function (id) { if (!isRevealed('nord', id) && !hiddenT) hiddenT = id; if (isRevealed('nord', id) && !seenT) seenT = id; });
  function fire(tile) {
    if (!tile) return { error: 'none' };
    FX.fired.length = 0; FX.counts = {}; FX.suppressed = 0; FX.lastEnc = {}; clearFx();
    S.log.push({ kind: 'battle', text: 'ember assaults ' + tile + ' round 1: 3 + 4 = 7 vs 2 + 1 = 3.' });
    render();
    return { seen: isRevealed('nord', tile), count: FX.counts.encounter || 0,
             nodes: document.querySelectorAll('#fxLayer .fx-encounter').length };
  }
  return { hiddenT: hiddenT, seenT: seenT, hidden: fire(hiddenT), revealed: fire(seenT) };
}