# EP 57: Rasengan nyata? (27 Des 2026)

The video uses the page scene from `../source` as its film set, directed to the narration.

- `film57.js`: beats, camera (one take), tornado, pull arrows, burst, Chidori, poses. `renderFrame(t)` needs no earlier frame.
- `ui27.html` + `ui.py`: text layer (badge, headline, per-word captions) as transparent PNG, so text can change without a new 3D render.
- `bake_poses.py`: hold pose with breathing and the two-hand pose, baked from the v60 scene with `pipeline3d/assets/karakter_kaus_hitam.glb` (same 19 bones as gi_putih.glb).
- Collider part (21.45 to 30.58 s): `pipeline3d/v60/body_2026-12-27_rasengan.js`.
- Order: `build.sh`, `render.sh` (resumable), `ui.py u57 60 0 2389`, Uncle Yons (`charframes60.py`, `charmask60.py`), `sfx60.py` with `sfx_events_27.json`, then `compose.sh`.
