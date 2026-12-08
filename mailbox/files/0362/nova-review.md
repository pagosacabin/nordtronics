1. MAJOR — `pocket-conquest-page/index.html:5121-5131`: The town-strike assault path applies its win-probability gate but never enforces `minRatio`. Thus, outside the explicitly allowed militia-1 opening grab, it can still launch a sub-1.5x assault and feed a town, bypassing the no-feed rule.
2. MAJOR — `pocket-conquest-page/index.html:5173-5201`: The EV and ratio checks use all `myCount` armies, but the eventual attack sends `garrisonCount(...)`; Economist/Balanced stacks on owned towns therefore assault with fewer armies than modeled, potentially crossing both gates incorrectly.

Verdict: FIX
