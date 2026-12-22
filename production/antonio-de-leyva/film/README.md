# Antonio de Leyva film — "The Winter at Pavia" — production log

Made 2 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`.

## Result

| File (in `out/`, not in git)       | What                                                                        |
| ---------------------------------- | --------------------------------------------------------------------------- |
| `antonio-de-leyva-film-16x9.mp4`   | 72.2 s master, 1280×720 H.264, AAC, −16.0 LUFS                              |
| `antonio-de-leyva-film-9x16.mp4`   | vertical cut (centre crop)                                                  |
| `video.en.vtt`, `transcript.txt`   | captions and narration text (VTT also in `public/media/antonio-de-leyva/`)  |
| `poster.jpg`                       | beat 6 frame (Leyva in his chair); also `src/assets/legends/antonio-de-leyva/video-poster.jpg` |
| `contact.jpg`                      | one frame every 2.5 s of the master                                         |

Loops for story mode (`public/media/antonio-de-leyva/loop-*.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter   | Shot | webm / mp4       |
| --------- | ---- | ---------------- |
| challenge | 2    | 0.29 / 0.31 MB   |
| odds      | 3    | 0.89 / 0.75 MB   |
| moment    | 5    | 0.41 / 0.40 MB   |

No loop for `beginning` or `legacy`: no shot shows what those chapters say. The chair shots (6, 61) are 5–6 s, too short for the 7-second loop source.

## Age fix (lead review, 2 December 2026)

The first cut showed Leyva white-bearded, nearer sixty than his documented forty-four. The lead approved redoing stills 6 and 61 and their shots with a man in his mid-forties: dark beard with some grey, weathered, visibly unwell, same clothing. Both new stills took only the face structure from the Caprioli engraving (not the white-bearded character sheet) plus the old still for composition.

- **61** (close-up): first take accepted, `c96beed3-74de-4f7c-9643-dea37dd78380`; shot `8de07b2c-986e-433c-9a56-5c2012af803b`, all 5 s used. The soldiers behind him wear rounded kettle hats.
- **6** (gate): take 1 `d5f7526c-ff33-4dc1-80a9-3ff4be6efc9e` had the right face but a small flag on a building beyond the gate and peaked helmets; take 2 `e9738406-d5ee-4c51-9f68-19c3cd05d30d` (an edit of take 1) turned into a scene of him being carried through the soldiers, still with peaked, morion-like helmets and frilled collars. Following the playbook (after two retakes, simplify), take 3 `e2b7d5d3-513a-47c5-812a-d5598fd1c49a` drops helmets altogether: the soldiers wear flat caps and walk away from the camera, out through the gate, so the direction of the sortie is now clear. Shot `da763710-79f7-4a9c-a048-4eeafaad19e2`: after 4 s the door changes shape and the soldiers fade into mist as ghostly figures, so only the first 4 s are used (beat 6 now plays 1.14× slower). Rejected takes are kept as `stills/6-take3-flag.png` and `stills/6-take4-helmets.png`; the first-cut versions as `stills/6-take2-old.png`, `stills/61-take1-old.png`, `shots/6-old.mp4`, `shots/61-old.mp4`.
- In the new shot 6 the Spanish and German soldiers are no longer told apart by dress (all in quilted doublets and flat caps); the script's check for this beat asks only that he is carried and seated with no fighting.

## Credits used: about 214 (budget about 180, stop line 220)

First cut about 183; the age fix the lead approved (about 24) came to about 30.5, because the gate still needed two extra takes (see "Age fix" below).

The Higgsfield account was shared with other film sessions running at the same time, so the balance drop is not this film's cost. The ledger below is from this film's own jobs at the prices the transaction list showed (Nano Banana "Pro" 3.5 per still, not the 2 in the playbook; Kling 1.5 per second confirmed: 8 s = 12, 9 s = 13.5, 10 s = 15). Narration and music are estimates at the playbook prices.

| Step            | Model (as run)                                             | Jobs                 | Credits |
| --------------- | ---------------------------------------------------------- | -------------------- | ------- |
| Narration       | Seed Audio, preset "Arthur"                                | 7 lines              | ≈ 5     |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2   | 1                    | 3.5     |
| Stills          | same                                                       | 10 + 3 retakes       | 45.5    |
| Shots           | Kling 3.0 std, silent, 79 s in all                         | 10                   | 118.5   |
| Music           | ElevenLabs Music v2.5, 74 s instrumental                   | 1                    | ≈ 10.8  |
| Age fix: stills | Nano Banana 2                                              | 4 (6 three times, 61 once) | 14 |
| Age fix: shots  | Kling 3.0 std, 6 s + 5 s                                   | 2                    | 16.5    |
| **Total**       |                                                            |                      | **≈ 214** |

No Seedance shot (it would have cost about 70 credits for the one scene where motion matters, beat 5).

### Job ids

- Narration: vo1 `e5cdbb7e-b830-49bf-a2a2-a6edb7fef2a1`, vo2 `ec28394c-795b-4816-90b0-0b983210d18e`, vo3 `aa8c7714-b651-495b-b255-1f8f73ead540`, vo4 `d90743f4-a1ce-4096-a300-2df8af05ebc1`, vo5 `b3da3e21-87cb-4b3b-97c8-2ede0834d939`, vo6 `0c5603ad-da6e-4e70-939b-e9847f470596`, vo7 `9390d245-671f-43b2-8802-0b79fad05f22` (vo7 hit the 6-concurrent-job limit twice; nothing was submitted those times).
- Portrait upload (face crop of the Caprioli engraving, no lettering): media `d6cf9b6e-c099-42c6-b292-468b4745d953`. Character sheet: `6dd4994b-130a-4052-a9c4-26849dd34d44`.
- Stills used: 1 `db52374f-3f0e-4a81-9b4a-fe50d7e657fa`, 2 `9001676c-ae55-4a87-81b5-6f8553823610`, 3 `85a0b8e5-5b55-43b7-8815-a68ff2bde16e`, 4 `053ae51a-d05e-49d4-aa85-cb92767a2bdd`, 41 `1a0b53db-0ab0-46dc-931f-b4919db2e57d`, 5 `21f79b8e-6787-4ffb-8206-c32641c55729`, 6 `e2b7d5d3-513a-47c5-812a-d5598fd1c49a` (age fix; first cut `1e06f448-eef7-4d50-956f-69dcb0dba794`), 61 `c96beed3-74de-4f7c-9643-dea37dd78380` (age fix; first cut `27d6608b-9158-49ec-ad01-d837e8ff6670`), 7 `8734680d-21cf-45a1-9046-fd0f0e636bfb`, 71 `c07db72d-2da3-4abb-9128-79d4a18de96f`.
- Stills rejected: 2 take 1 `5217a2d1-6d36-4a3d-be32-3ed3b46ea7b4`, 6 take 1 `3f99b437-074a-420f-a109-a728eb7ca2c5`, 71 take 1 `2b06db13-ae3d-469d-8093-fc15bb1917c0` (kept as `stills/*-take1.png`).
- Shots: 1 `81f74ada-b11a-4ef4-b492-43e074d95a5b`, 2 `6e108516-fd93-4d60-a315-ace50ac9909b`, 3 `a5d12317-2da2-4cfc-992e-f1e90671ae77`, 4 `567bf48d-5cde-486a-bdfe-99f42021ff8c`, 41 `52da58ad-9783-44bc-8c57-403a4a81aa28`, 5 `b47b7bd2-5a20-4cd4-83fd-63e0afe48152`, 6 `da763710-79f7-4a9c-a048-4eeafaad19e2` (age fix; first cut `6e015834-4a9a-45bc-a5d6-8c750f5f30e6`), 61 `8de07b2c-986e-433c-9a56-5c2012af803b` (age fix; first cut `5b14c39d-e815-4d99-b710-3ae872a82fdd`), 7 `328e803f-3933-4e68-8b93-262b7819aa8c`, 71 `65e382af-7ecb-4bb0-b189-3df8bc70bafa`.
- Music: `0269f533-09d8-4a0e-9bf6-5a92f0d8d391`.

## The cut

| Beat | Shots (usable s)        | Picture                                                                 |
| ---- | ----------------------- | ----------------------------------------------------------------------- |
| 1    | 1 (8)                   | brick walls and towers across a foggy winter river, one sentry          |
| 2    | 2 (10)                  | French camp on the plain, seen over the city battlements                |
| 3    | 3 (10)                  | soldiers and townspeople filling a breach in rain; flooded river, broken dam |
| 4    | 4 (9) + 41 (3.5), 1.21× | church turned mint, landsknechts waiting; then soldiers billeted at a townsman's table |
| 5    | 5 (10)                  | pikes and arquebuses through a gap in the park wall before dawn         |
| 6    | 6 (4) + 61 (5), 1.14×   | Leyva seated in a carrying chair in the gate as soldiers march out; then a closer view of him |
| 7    | 7 (8) + 71 (6, zoom 1.1)| empty trampled field, riderless horse, towers; then an engraved view of the Lombard plain |

Second shots are different angles of what the narration says: 41 is the billeting ("billeted soldiers on the townspeople … the citizens paid much of the cost"), 61 a closer view of Leyva in the chair, 71 the script's engraved map.

## Retakes and fixes

- **Still 2** (French camp): the first take put a second walled city on the horizon (reads as if Pavia were elsewhere) and small pennants on the tents. Retaken with an empty horizon and no pennants.
- **Still 6** (Leyva at the gate): the first take gave the arquebusiers peaked, ridged helmets close to the later morion/cabasset and ruff collars, both later than the 1520s. Retaken asking for round kettle hats or flat caps and plain collars. The retake was better but the lead arquebusier's kettle hat still had a slight point. Superseded by the age fix, whose gate still has no helmets.
- **Still 71** (map): the first take had river names written on it ("Ticino", "Po"). Retaken as an unlabelled engraved view; no lettering.
- **Shot 41**: from about half-way the husband and the child drift out of the picture and the bread disappears. Only the first 3.5 s are used; beat 4 plays 1.21× slower.
- **Shot 71**: a page edge and dark corners appear from about half-way as the camera pulls back. Cropped 10% (zoom 1.1); checked clean at the last frame.

## Checks made

- Every still viewed at 1280 px against the script's "check before animating" column, the "Do not show" list and the period list (walls without star bastions, no flags, 1520s dress, no comb morions, no red-and-yellow flag, no bodies, no capture scene, Leyva seated and carried, not on horseback). Still 6's helmets were also checked in a zoomed crop.
- Every shot viewed at 5%, 25%, 50%, 75% and 97% (`check/f*.jpg`).
- The built film's contact sheet: every shot once and in order, captions in place, disclosure on screen at the start, end card at the end. Frames at 1.5 s and 37 s viewed full size. Poster viewed.
- Narration lengths plausible (6.2–14.8 s for 16–26 words). Not listened to (no audio playback here). Music checked for length (74 s) and level only.

## For the editor to look at

- **Leyva's age** is fixed (see "Age fix"). The character sheet in `refs/` still shows the older face; it is no longer used in the film.
- **Shot 5's mist.** In its second half a thick bank of white mist rolls in from the right. It was prompted as mist, but it could be read as gunsmoke; no firing is shown. The `moment` loop includes it.
- **Shot 2's smoke.** A dark smoke column and a small fire appear at the right edge mid-shot (prompted as campfire smoke); it should read as the camp, not the walls, burning.
- **Shot 4's smith.** The hammer stroke is awkward in places (the hand changes grip); the apron has brown stains that are dirt or scorch, not blood, but check.
- **Shot 71** is a pictorial engraved view of a river plain, not an accurate map of Lombardy.
- **Resolution.** The script's deliverables ask for a 1080p master; `film.py` builds 1280×720, as for Elcano.
- **Unclear cost.** Stills cost 3.5 each here, not 2 as the playbook says; the playbook price may need updating.
