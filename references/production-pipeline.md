# Production pipeline — ANY song + this skill = voxel reel
1 Intake templates/song-intake.md: audio+rights, exact lyrics, mode batch2/batch1, couple lock, mood.
2 Timing: scripts/lyric_timing.py song lyrics.txt timings.json (whisper word times; lyrics text truth; manual if whisper unavailable, never guess).
3 Storyboard: templates/storyboard.json one scene/lyric line, hero word->literal object, set recipe, camera preset, pose/expression, particles, palette, type placement, transition. Approve before build.
4 Assets: character rig (character-sheet.md), set recipes, voxel words scripts/voxelize_text.py per hero word, procedural pixel textures code-drawn.
5 Render routes (pick by scene complexity/time): A three.js+Remotion instanced cubes (default, code, word extrude, particles, camera path keyframes); B fahniazz/shorts-studio-skills engine if installed (MIT, replace textures procedural); C Blender Eevee stills/hero scenes (best bloom/DOF, slowest); D PIL 2.5D parallax fallback demo only (demo/build.py pattern, not final quality). Render 720x1280 preview -> QA stills -> 1080x1920 final 30fps.
6 Audio: song untouched, loudnorm -14 LUFS TP-1, pop/chime SFX on hero word land optional low, no whoosh.
7 QA references/qa-gates.md + scripts/qa_check.py + 1fps contact sheet visual check. Fix fails, re-render.
8 Deliver MP4 + storyboard + timings; log scene count/avg length/palette vs refs.
Anti-hallucination: measure reference with scripts/analyze_reference.py before claiming style match; observed facts only in scene tables; uncertain lyric/word marked unclear; never invent timings, camera, colours from memory when frames exist.
