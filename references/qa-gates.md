# QA gates (measurable, any fail = NOT DONE)
1 Storyboard approved before build; every lyric line has scene, hero word, set, camera, particles.
2 Word timing: hero word pop within ±0.25s of sung word (check waveform/whisper).
3 Scene length 2.5-7s; no static hold >1s without camera/particle motion.
4 Couple lock: face/dress/hair identical scene1 vs last still.
5 Typography readable 360px wide, spelling exact vs lyrics.txt, batch2 in-world extruded (overlay=fail).
6 Particles visible every scene still; bloom only glow sources.
7 Camera smooth, no shake, transition blur only 0.3-0.6s.
8 scripts/qa_check.py: 720x1280 min (1080x1920 deliver), 30fps, loudness -14±1 LUFS TP<=-1, black segments 0.
9 Contact sheet 1fps reviewed visually; palette vs recipe; day-night arc as storyboard.
10 Rights: original/licensed song, procedural textures, no Mojang/reference frames in output or repo.
Failure modes: face drift, flat overlay, bottom captions, static slideshow, particle-less scene, word spelling matra error, camera shake, over-bloom washout, crowd clones same colour, planet/cage scale unreadable, loudness clip, copyrighted song/texture. Fix root, re-render scene, re-QA.
