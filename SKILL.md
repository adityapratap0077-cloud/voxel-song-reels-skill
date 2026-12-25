---
name: voxel-song-reels
description: Make original voxel (blocky) Hindi/Nepali song reels from ANY supplied song, measured from 9 reference videos frame-by-frame — same couple, one lyric line per scene, 3D voxel Devanagari words inside the world (batch2 default) or top pixel lyrics (batch1), literal lyric sets, slow camera, particles, day-night arc. Use when user gives a song and says voxel/minecraft-style/blocky couple/Sahiba-style song video, or gives this skill with a song. Style only; never copy reference frames/characters/songs; no Mojang assets.
---
# Voxel Song Reels — song in, reel out
Read references/ before building: style-dna, production-pipeline, character-sheet, camera-angles, lyric-typography, scene-recipes (24 sets), particles-palettes, qa-gates, scene-tables (measured v1-v9).
## Loop (never skip)
1. INTAKE templates/song-intake.md — audio+rights (original/user-owned/licensed only), exact lyrics, mode, couple lock, mood.
2. TIME scripts/lyric_timing.py — whisper word timings; lyrics text is truth; manual timing if whisper unavailable, never guess.
3. STORYBOARD templates/storyboard.json — one scene per lyric line, hero word -> literal object, set recipe, camera preset, pose/expression, particles, palette hex, type placement, transition. Show/approve before build.
4. BUILD character rig + sets + voxel words (scripts/voxelize_text.py) + particles + camera paths. Render route in production-pipeline.md (three.js/Remotion default).
5. QA references/qa-gates.md + scripts/qa_check.py + 1fps contact sheet. Any gate fail = NOT DONE, fix, re-measure.
## Anti-hallucination hard rules
1. Reference claims only from measured frames: scripts/analyze_reference.py (2fps frames, palette, cuts) + visual scene tables. Uncertain = marked unclear, never invented.
2. Same couple whole video — face, dress colours, hair, bindi, dupatta locked; drift = rebuild.
3. One lyric line = one scene/beat (batch1 measured shot avg 2.2-2.8s hard cut; batch2 morphing world, long close holds + fast inserts, whip/fly-through).
4. Batch2 words are extruded 3D voxel architecture in-world, pop on sung word ±0.25s, camera flies through; flat overlay = fail. Batch1 huge pixel Devanagari top-third. Never bottom captions.
5. Literal lyric illustration: word meaning becomes prop/set (cage/clock/curtain/planet/crowd).
6. Camera presets only (push/orbit/crane/top-down/low/fly-through/whip/spiral/tracking/close-up), smooth, no shake, micro-move always.
7. Particles every scene; bloom only moon/lights/words; palette per recipe hex.
8. Procedural code-drawn textures, original couple; no Mojang textures/characters/logo, no "Minecraft" branding, no reference frames/song reuse.
9. Day-night arc + expression close-up at emotional peak (batch2).
10. Deliver 1080x1920 30fps, -14 LUFS, contact sheet QA'd.
