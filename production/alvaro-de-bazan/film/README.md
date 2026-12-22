# Álvaro de Bazán film — production log

"From the Sea". Made 3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build alvaro-de-bazan`.

## Result

| File (in `out/`, not in git)     | What                                                                                       |
| -------------------------------- | ------------------------------------------------------------------------------------------ |
| `alvaro-de-bazan-film-16x9.mp4`  | 77.3 s master, 1280×720, AAC, −16 LUFS                                                   |
| `alvaro-de-bazan-film-9x16.mp4`  | vertical cut for social (centre crop)                                                      |
| `video.en.vtt`                   | captions (also in `public/media/alvaro-de-bazan/`)                                         |
| `transcript.txt`                 | narration text                                                                             |
| `poster.jpg`                     | poster frame, beat 6 (its frame falls on shot 61: the column of soldiers above the town on the bay, no caption on it) (also `src/assets/legends/alvaro-de-bazan/video-poster.jpg`) |
| `contact.jpg`                    | contact sheet, one frame every 2.5 s                                                       |

`stills-contact.jpg` (in this folder) shows the eleven stills used and the character sheet.

Story-mode loop (`public/media/alvaro-de-bazan/loop-moment.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| moment (The Defining Moment) | 6 | Painted animation of soldiers in morions and breastplates crowded in a flat-bottomed wooden barge whose ramp bow rests in the surf of a black volcanic beach, with oared galleys and a second barge behind them at dawn. | webm 0.69 MB, mp4 0.57 MB |

One loop, not three or four: only The Defining Moment (the Azores, 1582–1583) is what this film shows. The Beginning (Granada, Muros 1544), The Challenge (corsairs, Malta 1565), Against the Odds (Lepanto 1571) and The Legacy (the Armada plans, typhus in Lisbon) are not pictured in any shot, and the shipyard (shot 5) is the 1583 barges, not his father's ships, so it would not truly show The Beginning.

## Likeness

The legend's portrait is a posthumous engraving (Bartolomé Vázquez after Antonio Carnicero, 1759–1802; plate names the first marquis). Only the face was cropped from it (`check/face.jpg`, uploaded as media `7e8a2958-179c-4823-9b07-0ef53bf19ba4`) and passed as an image reference for the character sheet (`stills/charsheet.png`); the sheet was then the reference for every still. The face is an AI interpretation guided by a posthumous engraving, not a likeness; the film is labelled an AI-generated dramatization at the start and on the end card. Van Dyck's portrait (the son) was not used.

## Credits used: about 210 (budget about 190–210, stop line 220)

The Higgsfield account was shared with other film runs at the same time, so the figures are per-job prices kept in my own ledger: still 3.5, Kling std 1.5 per second; narration and music are estimates from the playbook prices.

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines (one submission hit the 6-job limit and was resubmitted; nothing was charged for it) | ≈ 5 (estimate) |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 3.5 |
| Stills | same | 11 + 6 retakes | 59.5 |
| Shots | Kling 3.0 std, silent | 11 + 1 re-animation, 87 s in all | 130.5 |
| Music | ElevenLabs Music v2.5, 80 s instrumental | 1 | ≈ 12 (estimate) |
| **Total** | | | **≈ 210** |

No Seedance shot: at about 7 credits a second it would have pushed the film past the stop line.

## Job ids

- Narration: vo1 `f44c378f-609d-4b8e-9821-4ae5ebda50ff`, vo2 `984f3e02-919e-47bd-94d3-0dac3d6c7009`, vo3 `3ba27ddd-52aa-4c43-8f97-c6c12e53947e`, vo4 `c81bc664-12b7-4559-b896-0c96321a47af`, vo5 `d32d77dd-9332-4e50-bc78-39ea760efea4`, vo6 `5ae77d2d-ddc4-4b9b-aab2-67e6b0c5d808`, vo7 `a6e6dbe1-f532-431e-bfbe-797ba611269e`. Line 3 had 1.6 s of leading silence; 1.2 s were cut locally (`audio/vo3-raw.wav` is the original).
- Character sheet: `67467ae6-dfad-46ba-8eab-3e7987902ebf`.
- Stills used: 1 `dedb31ac-1fb8-4824-835c-66fcae053a7e` (retake), 11 `81e603b3-4743-4e97-af29-f5fe94f5f7a0` (retake), 2 `9c6e3a88-508f-42e8-9664-9a7359b916e1`, 3 `5250bb4e-0584-43cb-a3c7-289716d005a9`, 4 `b7dbd491-f0a0-43b2-bec4-3aecd4f04d59`, 41 `5fd9dda4-d5ff-4bea-ad36-2ce52e753a83` (second retake), 5 `490aa2e7-0b26-4e8b-8a68-290842f3f6f4`, 6 `cf38cbcf-b1ee-49cd-a145-f81b9c4ac1e1` (retake), 61 `dcaed590-e9c6-4337-b03b-e49d62843f97` (retake), 7 `114016f8-88d3-4dd1-947e-c137aab8caba`, 71 `27281629-30e8-4b7c-9bf1-2a242cda6f40`.
- Stills rejected (kept as `stills/*-take*.png`): 1 `430b86ab-fe83-4600-9e85-dec0061c1e1c`, 11 `1dca0371-fe3f-448b-ac19-644fb81cc5bf`, 41 `3659bfe0-4bc8-452c-8e44-2728181a1570` and `be6fbf87-a23b-483f-909e-b9b6a2982018`, 6 `337d1b31-9664-4b59-8e5e-ec941e6f9860`, 61 `0d7a9bbf-518f-4ecb-9489-301de79696f9`.
- Shots: 1 `f6fb24d8-ddc5-4642-8424-8da1d16fa85f`, 11 `d3d4ae7f-b289-44aa-9b0c-6a83048e884a`, 2 `bc423b7c-e385-42ef-b7f8-218806db918d`, 3 `55a8e54f-01bc-4241-94d2-f562d92275ee`, 4 `9120bc56-abfa-4632-8eef-c694d53a20c4`, 41 `8fc47f59-f90e-4be5-991e-7f95ba02bbf8`, 5 `0150c489-0e82-4e9a-95b9-f1a7c49c33bb`, 6 `a0fde5b6-1a1e-4fd0-8529-242ed4a06907`, 61 `bd9fb583-34b1-4120-9b38-bf9517016e4a`, 7 `8b4fa88e-24e4-4e8d-8dc7-e75ce5b9a12f` (re-animation; first take `dd7bcaf3-9b17-43a7-aa74-db9f33753df6` kept as `shots/7-take1.mp4`, not used), 71 `6a983a98-9573-40ba-ac7b-27f88942be4c`.
- Music: `8f8dfd1f-a138-425b-bd5b-82bd2b8d18db`.

## Retakes and why

- **Still 1** (the two fleets): small pale pennants on many mastheads. Retaken asking for bare mastheads; the retake still has one small pale pennant on the left-hand ship, which leaves the frame during the push-in (see below).
- **Still 11** (Bazán at the rail): reddish pennants on the distant ships. Retaken; the retake has two faint grey pennants in the hazy background.
- **Still 41** (Bazán close-up): first take held a modern diamond-flap envelope and had a lighthouse behind him; second take again an envelope, and northern-European houses with chimneys. Simplified on the second retake: head and shoulders, hands out of frame, no paper, low whitewashed Azorean houses with basalt corners.
- **Still 6** (the landing): a flag with a faint emblem on a galley's stern. Retaken with plain sterns and bare mastheads.
- **Still 61** (the column and the town): red flags on ships anchored in the bay. Retaken with the bay empty except two rowing boats.
- **Shot 7** (the oar deck): in the first animation the camera pulled back with the oars vanishing and the oarsmen blurring into each other at about 3.5 s and at the end. Re-animated with an almost locked-off camera. The new take is steadier, but see "For the editor" below.
- **Shot 3**: after about 6.5 s the lowered cloth ends up hanging over the far ship's hull; only the first 6.4 s are used (beat 3 plays 1.15× slower).
- **Shot 71**: the map's edge and the table appear after about 4.5 s; 4.5 s are used with a 1.06 zoom (beat 7 plays 1.09× slower).

## Checks made

- Narration lengths checked against word counts (vo1 23 words in 14.0 s, with spoken dates; vo4 32 words in 14.3 s; the rest 1.9–2.5 words per second, after trimming line 3's lead silence); text word for word from the script's Voiceover column.
- Every still viewed at full frame before animation, and zoomed where flags might be, against the script's "check before animating" column and "Do not show" list: 1580s galleons, naos and oared galleys only; no legible text (the chart in still 2 and the map in still 71 have no lettering); no executions, scaffold, gallows, blade or bodies in the Vila Franca still (4), the prisoners seen in a line from behind, the guards' pikes upright; no bodies, blood or close fighting in the battle (3) or landing (6); barges are wooden with hinged ramp bows and towed by galleys (5, 6); soldiers in mixed morions, brimmed hats and breastplates, no uniforms (6, 61); defenders only as small figures behind distant walls (6); oarsmen shown with a chain at the ankle but no whips or injuries (7); no Armada imagery; the king not shown (still 2 shows only a hand).
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`), plus extra frames where something moved (shots 3, 7, 71).
- Built film checked on `out/contact.jpg`: every shot appears once and in order (1, 11, 2, 3, 4, 41, 5, 6, 61, 7, 71), captions readable, the disclosure at the start, the end card at the end. The poster frame (`out/poster.jpg`) was viewed; it has no caption or text on it. The loop's first frame (`loop-moment.jpg`) was viewed.

## For the editor to look at

- **Pennants.** The final stills 1 and 11 still carry one or two small, plain, colourless pennants on distant mastheads (no emblem, no colours, no national ensign). The engraved ships on the map (71) and the chart (2) have tiny plain pennants as part of the engraving style. The only flag the script asks for is the one coming down in shot 3, shown as a plain pale cloth.
- **Shot 7 (the oarsmen).** In both animations, when the oarsmen lean back the outboard parts of the oars seem to vanish behind the gunwale, so for a moment they seem to hold short looms. The re-animated take is steadier and I kept it rather than spend a third animation; please judge it at full speed.
- **Still 4**: Bazán holds a small sealed letter whose shape (a diamond flap) looks more like a later envelope than a 1580s folded packet; it is tiny in the frame.
- **Still 1 and 71**: the volcanic peaks show small wisps of smoke. No eruption is claimed; it is a painterly touch, but could be read as one.
- **Still 61**: the landscape is a little drier and more mountainous than Terceira; the column winds along the hill rather than visibly entering the town. A thin smoke trace over the far hills was prompted as "old smoke", not a burning town.
- **Beat 7**: the narration names Lisbon and his death; nothing of Lisbon or his death is shown. The script's shot list (the oar deck, then the engraved Azores map) is followed.
- **Beat 4**: the second shot (41) is a new angle on what the narration says ("Bazán carried the order out"): Bazán alone, eyes lowered, in the harbour. No order or paper is visible in it.
- The 1583 date follows the script (26 July, from the Revista General de Marina); the RAH gives 23 July for the surrender.
- The voice and the music were not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
