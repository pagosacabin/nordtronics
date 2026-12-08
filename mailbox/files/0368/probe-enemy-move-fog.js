() => {
  S.fogOn = true;
  var cap=null,id; for (id in S.tiles) if (S.tiles[id].terrain==='capital'&&S.tiles[id].capitalSide==='nord'){cap=id;break;}
  var a=null,b=null;
  neighbors(cap).forEach(function(n){
    if(a) return; var t=S.tiles[n]; if(!t||t.terrain==='capital'||t.terrain==='town') return;
    var far=neighbors(n).filter(function(m){var u=S.tiles[m];return u&&m!==cap&&S.fog.nord.indexOf(m)<0&&u.terrain!=='capital'&&u.terrain!=='town'&&!u.camp&&!u.owner;})[0];
    if(!far) return; a=n; b=far;});
  if(!a) return {error:'no pair'};
  S.tiles[a].owner='ember'; S.tiles[a].armies=3;
  if(window.FX) FX.counts={};
  render();
  // seed the diff snapshot with a render, then apply the move as a state change and render
  S.tiles[a].armies=2; S.tiles[b].owner='ember'; S.tiles[b].armies=1;
  render();
  var el=document.querySelector('#board [data-tile="'+b+'"]');
  return {a:a,b:b,revealedAfter:isRevealed('nord',b),
    slideNodes:document.querySelectorAll('#fxLayer .fx-slide, #board .slide, .move-dot').length,
    slideCount:(window.FX&&FX.counts&&FX.counts.slide)||0,
    stillFog:!!(el&&el.classList.contains('fog'))};
}