
import base64, hashlib, json
from playwright.sync_api import sync_playwright
ART="/home/astroboy/wt/0298-integration/pocket-conquest-page/art/"
def fp(name):
    b=open(ART+name,"rb").read()
    uri="data:image/webp;base64,"+base64.b64encode(b).decode()
    return hashlib.sha256(uri.encode()).hexdigest()[:16]
want={"emberhold":fp("fall-emberhold.webp"),"frosthold":fp("fall-frosthold.webp")}
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="chrome", args=["--no-sandbox"])
    p=b.new_page(viewport={"width":390,"height":844})
    p.goto("http://127.0.0.1:8977/index.html", wait_until="load")
    for winner in ("nord","ember"):
        out=p.evaluate("""(winner) => {
          S = newState(fixedLayout(V11_SHAPE)); S.turn=winner; S.ply=12; S.log=[];
          S.techs={nord:[],ember:[]}; S.researchedPly={nord:0,ember:0};
          S.winner=winner; ui.fallKey=null; showScreen('game');
          var loser = winner==='nord'?'ember':'nord';
          S.tiles[winner==='nord'?'B2':'F6'].owner=winner;
          S.tiles[winner==='nord'?'F6':'B2'].owner=winner;
          announceFall();
          var el=document.getElementById('fallOverlay');
          return {capital: el.getAttribute('data-capital'),
                  img: getComputedStyle(el.querySelector('.fall-backdrop')).backgroundImage};
        }""", winner)
        uri=out["img"].split('url("')[-1].rstrip('")')
        got=hashlib.sha256(uri.encode()).hexdigest()[:16]
        res[out["capital"]]={"match": got==want[out["capital"]], "want":want[out["capital"]], "got":got,
                             "len":len(uri)}
    b.close()
print(json.dumps(res, indent=1))
