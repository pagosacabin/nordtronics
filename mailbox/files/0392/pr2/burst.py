
import urllib.request, collections, concurrent.futures, ssl
URL="https://nordtronics.io/pocket-conquest-preview/bridge/health"
def hit(_):
    req=urllib.request.Request(URL, headers={"User-Agent":"Mozilla/5.0 (proof-0392pr2)"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return type(e).__name__
with concurrent.futures.ThreadPoolExecutor(max_workers=30) as ex:
    codes=list(ex.map(hit, range(80)))
print(collections.Counter(codes))
