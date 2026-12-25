---
name: voxel-song-reels
description: Make original chibi voxel (blocky) Hindi/Nepali song reels like the measured Sahiba-style references — same couple, one lyric line per scene, 3D voxel Devanagari words inside world (batch2) / top pixel lyrics (batch1), slow camera, particles. Use when user says voxel song, minecraft style song video, blocky couple reel, Sahiba style. Style only, never copy reference frames/characters/songs; no Mojang assets.
---
# Voxel Song Reels
Loop: STUDY reference frame-by-frame → MEASURE → BUILD scene-per-lyric → QA gates. Read references/ before building.
## Anti-hallucination rules (hard)
1. Measure reference first: extract 1fps frames + contact sheet, duration/res/fps, scene cuts, lyric timing. Never invent camera/colour/lyric placement from memory.
2. Same couple whole video: identical face, dress colours, hair, bindi, dupatta. Reject drift.
3. One lyric line = one scene (3-5s), hard cut on lyric change. No dialogue, no bottom captions.
4. Lyrics: huge Devanagari pixel font, top third, 1-3 words, glow, colour per scene, word appears with sung word (whisper timing).
5. Camera slow push/orbit/crane/top-down/low-angle only. No shake, smooth ease, DOF.
6. Particles mandatory every scene (petals/rain/sparkles/fireflies/leaves).
7. Procedural code-drawn pixel textures only. No Mojang textures/characters/logo, no "Minecraft" branding.
8. Original/licensed song only. Never reuse reference audio.
9. Literal lyric illustration: scene shows what line says.
10. QA gates in references/qa-gates.md; any fail = NOT DONE, fix, re-measure.
## Build order
Character sheet → 6 sets → camera presets → particles → lyric layer → bloom → render 720x1280, upscale 1080x1920. Engines: fahniazz/shorts-studio-skills (MIT, closest) or custom three.js/Remotion or Blender Eevee. See references/style-dna.md.

## Batch2 rules (5 refs, STUDY2)
11. Words are 3D voxel architecture in-world, extruded, shadowed; camera flies through letters. Flat overlay fails batch2.
12. One continuous morphing world; whip-pan/zoom-through/spiral transitions, not hard-cut slideshow.
13. Day-night arc + expression close-ups + literal lyric object (cage/clock/curtain/planet).
