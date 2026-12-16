
() => {
  setBoardSize('8x8');
  S = newState(); S.fogOn = false; S.turn = 'nord'; S.ply = 17; S.winner = null;
  var caps = {}, towns = [];
  Object.keys(S.tiles).forEach(function (id) { var t=S.tiles[id];
    if (t.terrain === 'capital') caps[t.capitalSide] = id;
    if (t.terrain === 'town') towns.push(id); });
  S.tiles[caps.nord].owner='nord'; S.tiles[caps.nord].armies=12;
  S.tiles[caps.ember].owner='ember'; S.tiles[caps.ember].armies=12;
  if (towns.length) { S.tiles[towns[0]].owner='nord'; S.tiles[towns[0]].armies=7; }
  S.fog = { nord: Object.keys(S.tiles), ember: Object.keys(S.tiles) };
  ui.started=true; ui.mode='computer'; ui.localSide='nord';
  ui.sel=caps.nord; ui.assault=null; ui.moveCount=0;
  setDrama(false); if (typeof zoomTo==='function') zoomTo(1); showScreen('game'); render();
  document.getAnimations().forEach(function (a) { try { a.pause(); a.currentTime = 0; } catch (e) {} });
  return 1;
}