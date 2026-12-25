#!/usr/bin/env python3
"""Devanagari word -> voxel grid JSON (in-world 3D letters). Usage: voxelize_text.py 'पिंजरा' out.json [cols]
Render text with Noto Devanagari, threshold, emit occupied cells. Extrude depth 2-4 cubes in engine, bevel by skipping edge cells lighter material, cast shadow."""
import sys,json
from PIL import Image,ImageDraw,ImageFont
word,out=sys.argv[1],sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 48
font="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Black.ttf"
im=Image.new("L",(cols*16,cols*8),0); d=ImageDraw.Draw(im)
for size in range(200,10,-4):
 f=ImageFont.truetype(font,size)
 if d.textlength(word,font=f)<cols*15: break
d.text((8,8),word,font=f,fill=255)
im=im.resize((cols,cols//2)); px=im.load()
cells=[[x,cols//2-1-y] for y in range(cols//2) for x in range(cols) if px[x,y]>110]
json.dump({"word":word,"cols":cols,"rows":cols//2,"cells":cells,"depth_cubes":3},open(out,"w"),ensure_ascii=False)
print(word,len(cells),"cubes x depth 3")
