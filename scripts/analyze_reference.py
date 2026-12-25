#!/usr/bin/env python3
"""Measure a reference voxel reel: meta, 2fps frames, contact sheet, palette, cut candidates.
Usage: analyze_reference.py VIDEO OUTDIR"""
import sys,os,subprocess,json,collections,statistics
from PIL import Image
def main():
 v,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True)
 j=json.loads(subprocess.check_output(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",v],text=True))
 meta={"duration":float(j["format"]["duration"]),"streams":j["streams"]}
 subprocess.run(["ffmpeg","-y","-v","error","-i",v,"-vf","fps=2,scale=270:480",os.path.join(out,"f%04d.jpg")],check=True)
 subprocess.run(["ffmpeg","-y","-v","error","-i",v,"-vf","fps=1,scale=180:320,tile=8x12:margin=4:padding=4","-frames:v","1",os.path.join(out,"sheet.jpg")])
 for th in (0.2,0.35):
  r=subprocess.run(["ffmpeg","-i",v,"-vf",f"select='gt(scene,{th})',showinfo","-f","null","-"],capture_output=True,text=True)
  meta[f"cuts_{th}"]=[round(float(l.split("pts_time:")[1].split()[0]),2) for l in r.stderr.splitlines() if "showinfo" in l and "pts_time:" in l]
 cols=collections.Counter(); bright=[]
 for fn in sorted(os.listdir(out)):
  if fn.startswith("f") and fn.endswith(".jpg"):
   im=Image.open(os.path.join(out,fn)).convert("RGB").resize((54,96))
   for r,g,b in im.getdata(): cols[(r//32*32+16,g//32*32+16,b//32*32+16)]+=1; bright.append((r+g+b)/3)
 meta["palette_top"]=[("#%02x%02x%02x"%c,round(n/sum(cols.values())*100,1)) for c,n in cols.most_common(10)]
 meta["mean_brightness"]=round(statistics.mean(bright),1)
 json.dump(meta,open(os.path.join(out,"meta.json"),"w"),indent=1); print(json.dumps(meta,indent=1))
if __name__=="__main__": main()
