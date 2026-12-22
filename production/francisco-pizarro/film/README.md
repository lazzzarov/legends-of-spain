# Francisco Pizarro film — production log

"The Square at Cajamarca". Made 2 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`.

## Result

| File (in `out/`, not in git)          | What                                                                         |
| ------------------------------------- | ---------------------------------------------------------------------------- |
| `francisco-pizarro-film-16x9.mp4`     | 78 s master, 1280×720, AAC, −16.2 LUFS                                       |
| `francisco-pizarro-film-9x16.mp4`     | vertical cut (centre crop)                                                   |
| `video.en.vtt`, `transcript.txt`      | captions and narration text (VTT also in `public/media/francisco-pizarro/`)  |
| `poster.jpg`                          | beat 4 (the friar holding up the book before the litter); also `src/assets/legends/francisco-pizarro/video-poster.jpg` |
| `contact.jpg`                         | `film.py check` sheet, one frame every 2.5 s                                 |
| `stills-contact.jpg`                  | the 12 stills used                                                           |

Site loops (`public/media/francisco-pizarro/loop-*.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Size (webm / mp4) |
| ------- | ---- | ----------------- |
| odds    | 3 (Andean envoys meet Spanish riders on a stone road) | 0.35 / 0.30 MB |
| moment  | 51 (the empty litter at nightfall)                    | 0.22 / 0.28 MB |
| legacy  | 7 (Andean allies and Spanish riders enter Cuzco)      | 0.49 / 0.47 MB |

`beginning` and `challenge` have no loop: no shot shows what those chapters describe (Trujillo, the Caribbean, Gallo, Tumbes).

Rebuild: `python production/tools/film.py build francisco-pizarro` (then `check`, `loops`).

## Credits used: about 212 (budget about 180, stop line 220)

The account was being used by other films at the same time, so the balance difference means nothing; the figures below are this film's own jobs at the prices the transaction log charged.

| Step            | Model (as run)                                         | Jobs                    | Credits |
| --------------- | ------------------------------------------------------ | ----------------------- | ------- |
| Narration       | Seed Audio, preset "Arthur"                            | 7 lines                 | ≈ 6.5 (0.6–1.2 each; exact lines not separable in the shared log) |
| Character sheet | Nano Banana Pro requested, service ran Nano Banana 2   | 1                       | 3.5     |
| Stills          | same                                                   | 12 + 5 retakes          | 59.5    |
| Shots           | Kling 3.0 std, silent                                  | 12 + 1 re-animation (87 s) | 130.5 (incl. 10.5 for the re-animation) |
| Music           | ElevenLabs Music v2.5, 80 s instrumental               | 1                       | ≈ 11.6  |
| **Total**       |                                                        |                         | **≈ 211.6** |

Over the 180 target because stills cost **3.5 credits each, not 2** as the playbook lists (+27 over 18 images). The playbook's still price should be updated. No Seedance shot was used.

## Job ids

- Portrait upload (face reference only): media `376069a6-8f13-458f-b3fe-a1de5d9dfacd`
- Narration vo1–vo7: `a21d0de1-a6f2-45a4-a361-a9387bacd525`, `c45b6757-1457-4bef-9a88-400ab87d3f0c`, `39b2ebbe-7e1c-4004-a42a-62865359e723`, `07c14a66-4791-443b-b8cb-a7d57458f980`, `50c392f1-56e9-44a1-8015-1677288d53a6`, `94777482-6ce6-45aa-ba44-a486a0fc34fd`, `da9f1a0d-0c9d-4170-a397-cd6493aaac2b`
- Character sheet: `519485f1-3b1b-4831-8a17-1428e339d3b0`
- Stills used: 1 `6718e87a-c176-4540-b81b-431e1c09ff8a` · 21 `a95c8efb-6fcb-4c05-aaa8-ccf46c5f401c` · 2 `ca69e414-52e8-4957-a3af-5e3bb9ae5e22` · 31 `0b02438d-9e4d-4f23-bf97-d2e61eb51bc2` · 3 `0a64bb85-033f-400d-b78c-e736298b8024` · 4 `7865c0b0-a545-4a1e-8011-765b7f734468` (cropped, uploaded as media `c621c79c-6603-494d-8940-a9899a2c3e59`) · 41 `3263fcd1-fe61-4a89-be90-b25ce87e2235` · 5 `ecde74eb-4f41-4d64-90cb-6f1281cc83b4` (cropped, media `d8067574-1a15-4637-b1f7-cba432e8b859`) · 51 `458201c6-2111-4462-bf24-b19dacd3c058` · 6 `3d5d860d-3fb1-45a7-b418-a002a4803ad0` · 7 `a61a2d68-8299-4bb8-8c31-186551285436` · 71 `eb2dd46c-095c-4df0-a91b-eb74e5b8a2df`
- Rejected stills: 4 `fb4ac7a8-42d5-4f4c-9620-e5c14783ec9f` · 41 `c8becc17-3e53-4461-ba05-c958acb8122e` · 51 `41052050-22f1-4bba-bdd7-5481f61cf28a` · 7 `5bdc913b-9ed7-4c23-a604-87c15ff559e0` · 71 `aed5d2a8-d13e-4a1c-9337-7ec22943217c`
- Shots: 1 `06bf44fd-1ecd-4f36-9c2e-1ca1aa559c74` · 21 `e7d447df-d0fb-4d55-aed0-4a6aaf735afc` · 2 `8ca294dc-52e1-4342-9b18-1a30e23c4849` · 31 `9b0fef99-3cd4-4dc2-942b-ec4cdde4a7e0` · 3 `3bace7de-f626-40a2-b8f0-9c3842afc0e3` · 4 `a1c00243-539e-4f5c-8c14-95cff03916f5` · 41 `77d52ebf-26b4-491e-9eda-da45174f8807` · 5 `67f19089-282a-45bb-b9f9-1b26ed8cc6a0` · 51 `19e11ef3-754c-4180-9805-59fc1cab1ca4` · 6 `9bb32701-295b-4f5b-a4c8-8948b14777b2` (rejected first take `2d0e0b9c-fd57-465a-a334-8f640bc3a298`) · 7 `a22d4352-fa0e-4cfb-96a7-5a9f9e9e011a` · 71 `c991c0e8-0fa3-4861-8e38-03aa476db96b`
- Music: `33ea1398-5aff-4e62-ad1b-da451ed6ca65`

## The cut

| Beat | Shots (usable s) | Notes |
| ---- | ---------------- | ----- |
| 1 | 1 (9) | doorway, soldiers waiting, empty square; played 1.09× slower |
| 2 | 21 (6) + 2 (6) | Pizarro at Toledo looking at the sealed grant he cannot read; then the document and his hand, not writing |
| 3 | 31 (7) + 3 (7) | Atahualpa's army encampment on the slopes; envoys of another Andean people meet Spanish riders |
| 4 | 4 (3.8) + 41 (5) | the litter in the square; the friar holds up the closed book. Played 1.19× slower |
| 5 | 5 (7) + 51 (7) | gunsmoke from the doorways, no people; the empty litter at nightfall, no people |
| 6 | 6 (7) | ransom room: Andean metalwork, furnace, plain bars; no execution |
| 7 | 7 (7) + 71 (7) | Andean allies in front, Spaniards behind, entering Cuzco; clouded mountains |

No picture is used twice. Captions are the script's on-screen text; beat 1 and the last beat carry none (the disclosure and the end card cover them).

## Retakes and fixes

- **Still 4** (litter in the square): first take had attendants holding staffs, one with a spear point. The script says attendants carry no weapons. Retaken with "empty hands, no staffs"; the retake still had two thin plain rods (no points) in the back ranks. Cropped 16% from the right to remove the more visible one. One small pointless rod remains at the right of the back rank.
- **Still 41** (friar and book): spears in the crowd, European tiled and plastered houses with windows, a canopy over the litter. Retaken; the retake is clean.
- **Still 5** (gunsmoke): a European church tower and buildings with faint figures at the right. Fixed by cropping to the left 68% of the frame (1871×1044); no retake needed.
- **Still 51** (empty litter): scattered gold discs read as coins, and the litter looked like a European chest with a lock hasp. Retaken; clean. The retake shows the litter upright, not lying on its side as the shot list says.
- **Still 7** (Cuzco): plastered upper storeys with windows (colonial Cuzco, not 1533) and a distant town. Retaken with walls of fitted stone topped by thatch; clean.
- **Still 71** (mountains): came out as recognisably Machu Picchu, a site the narration does not mention. Retaken as anonymous mountains with terraces.
- **Shot 6**: the camera pushed far into the room and a glow appeared in the empty niche from about 4 s, leaving too few usable seconds. Re-animated with a gentler move; the new take keeps the furnace and bars in frame.
- **Shot 4**: the litter slides off the right edge after about 4 s; trimmed to 3.8 s.
- **Narration**: vo1 had 1.8 s of leading silence and vo6/vo7 long trailing silences; trimmed. Raw downloads kept in `audio/raw/`.

## Checks made

- Every still viewed full size (and zoomed where text or weapons might hide): no legible text (the documents in 2 and 21 show only illegible pseudo-script), no flags, no comb morions or crested helmets (all Spanish helmets are open brimmed cabasset/kettle-hat shapes), no coins, no bodies or blood, no feathered or Mexica costume. Andean people are shown in woven tunics and mantles with ear spools, and the allied groups in 3 and 7 are dressed differently from the Inca court and from each other.
- Every shot checked at start, middle and end (`shots/frames-*.jpg`), and in between where drift was suspected.
- Character: the sheet took only the face from the Coutan portrait (no plumed hat); Pizarro's face appears in shot 21 and matches the sheet. Shown bareheaded in a plain doublet at Toledo (1529), not armoured.
- Final film: `film.py check` contact sheet viewed; each shot appears once and in order, captions readable (checked at full size on the long beat 5 caption), disclosure in the first 3.5 s, end card at the end. Loudness −16.2 LUFS.
- Narration lengths plausible (about 2.5 words a second once silences are removed); the voice itself was not listened to (no audio playback here).

## For the editor to look at

- The total is about 212 credits, over the 180 target (still price 3.5, not 2).
- Inca architecture is from general knowledge, not checked against a source: long halls with thatched roofs and stone doorways (the doorways in 1, 4 and 41 are mostly rectangular rather than trapezoidal), fitted polygonal masonry in Cuzco. Royal dress (red fringe, ear spools, tocapu tunic) and the chequered tunics of the attendants are likewise from general knowledge.
- Atahualpa's army is shown in white canvas tents (still 31). Plausible, but not checked.
- Still 4: one thin plain rod is held by someone at the back right; not a weapon, but you may prefer it gone.
- Still 51: the litter is upright, not on its side.
- Shot 1 makes a lateral move rather than the planned push-in; nothing drifts.
- Shot 6: some vessels (a silver tankard, two-handled jars) look more European than Andean.
- The music was not listened to; it was prompted for a quiet opening, a tense middle that breaks off, and a mournful close.
