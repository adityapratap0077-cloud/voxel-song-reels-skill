#!/usr/bin/env python3
"""Measurable QA: duration/res/fps/loudness/black frames. Usage qa_check.py VIDEO"""
import sys,subprocess,json,re
v=sys.argv[1]
j=json.loads(subprocess.check_output(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",v],text=True))
s=[x for x in j["streams"] if x["codec_type"]=="video"][0]
print(f"duration={float(j['format']['duration']):.2f}s res={s['width']}x{s['height']} fps={s['avg_frame_rate']}")
r=subprocess.run(["ffmpeg","-i",v,"-af","loudnorm=print_format=json","-f","null","-"],capture_output=True,text=True)
m=re.search(r'"input_i"\s*:\s*"([^"]+)".*?"input_tp"\s*:\s*"([^"]+)"',r.stderr,re.S)
print("LUFS/TP:",m.groups() if m else "n/a","target -14±1 / <=-1")
r=subprocess.run(["ffmpeg","-i",v,"-vf","blackdetect=d=0.5:pix_th=0.05","-f","null","-"],capture_output=True,text=True)
print("black_segments:",r.stderr.count("black_start"),"(must be 0 unless intentional void <0.5s)")
