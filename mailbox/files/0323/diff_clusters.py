
import numpy as np
from PIL import Image
from scipy import ndimage
out="/home/astroboy/nordtronics/mailbox/files/0323/shots"
for scheme in ("light","dark"):
    a=np.asarray(Image.open(f"{out}/before-{scheme}-390.png").convert("RGB")).astype(int)
    b=np.asarray(Image.open(f"{out}/after-{scheme}-390.png").convert("RGB")).astype(int)
    d=np.abs(a-b).sum(axis=2)
    mask=d>24
    lab,n=ndimage.label(mask, structure=np.ones((3,3)))
    print(scheme,"shape",a.shape,"differing px",int(mask.sum()),"clusters",n)
    objs=ndimage.find_objects(lab); boxes=[]
    for i,sl in enumerate(objs):
        cnt=int((lab[sl]==i+1).sum())
        if cnt<50: continue
        boxes.append((sl[1].start,sl[0].start,sl[1].stop,sl[0].stop,cnt))
    boxes.sort(key=lambda t:-t[4])
    for bx in boxes[:6]:
        print("   css x%.0f-%.0f y%.0f-%.0f px=%d"%(bx[0]/2,bx[2]/2,bx[1]/2,bx[3]/2,bx[4]))
    print("   clusters>=50px:",len(boxes), "small noise px:", int(mask.sum())-sum(t[4] for t in boxes))
