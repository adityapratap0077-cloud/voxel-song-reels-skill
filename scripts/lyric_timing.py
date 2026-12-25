#!/usr/bin/env python3
"""Song -> word timings. Preferred: faster-whisper local snapshot (see AGENTS proxy fix).
Fallback: user supplies lyrics.txt one line per scene; distribute by detected vocal onsets is NOT reliable -> mark timings MANUAL.
Usage: lyric_timing.py song.mp3 lyrics.txt out.json"""
import sys,json,os
song,lyr,out=sys.argv[1],sys.argv[2],sys.argv[3]
lines=[l.strip() for l in open(lyr,encoding="utf-8") if l.strip()]
try:
 from faster_whisper import WhisperModel
 model=os.environ.get("WHISPER_MODEL","small")
 m=WhisperModel(model,device="cpu",compute_type="int8")
 segs,_=m.transcribe(song,language="hi",word_timestamps=True)
 words=[{"word":w.word.strip(),"start":round(w.start,2),"end":round(w.end,2)} for s in segs for w in (s.words or [])]
 json.dump({"source":"whisper","lines":lines,"words":words},open(out,"w"),ensure_ascii=False,indent=1)
 print(len(words),"words timed; align to supplied lines, fix misheard words to lyrics.txt (lyrics are truth)")
except Exception as e:
 json.dump({"source":"MANUAL_REQUIRED","error":str(e),"lines":lines,"words":[]},open(out,"w"),ensure_ascii=False,indent=1)
 print("Whisper unavailable:",e,"-> time each line by ear in editor, fill storyboard start/end. Never guess timings.")
