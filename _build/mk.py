from PIL import Image
import numpy as np
def clean(src, dst, pad=10, maxw=None):
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.int32)
    # distance from white
    d=(255-im).max(axis=2)
    alpha=np.clip((d-14)*255/40,0,255).astype(np.uint8)
    ys,xs=np.where(alpha>40)
    y0,y1,x0,x1=max(ys.min()-pad,0),ys.max()+pad,max(xs.min()-pad,0),xs.max()+pad
    rgb=im.astype(np.uint8)
    out=np.dstack([rgb,alpha])[y0:y1,x0:x1]
    o=Image.fromarray(out,'RGBA')
    if maxw and o.width>maxw: o=o.resize((maxw,int(o.height*maxw/o.width)),Image.LANCZOS)
    o.save(dst); print(dst,o.size)
clean('/mnt/user-data/uploads/baba8c74-image.png','/tmp/site/assets/logo.png',maxw=900)
clean('/mnt/user-data/uploads/d4a9e0c8-image.jpg','/tmp/site/assets/simbolo.png')
s=Image.open('/tmp/site/assets/simbolo.png'); 
c=Image.new('RGBA',(max(s.size),)*2,(0,0,0,0)); c.paste(s,((c.width-s.width)//2,(c.height-s.height)//2),s)
c.resize((180,180),Image.LANCZOS).save('/tmp/site/assets/apple-touch-icon.png'); c.resize((48,48),Image.LANCZOS).save('/tmp/site/favicon.png')
