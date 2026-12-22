# Fadrique de Toledo film — production log

"Two Crowns, One Fleet". Made 3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build fadrique-de-toledo`.

## Result

| File (in `out/`, not in git)        | What                                                                          |
| ----------------------------------- | ----------------------------------------------------------------------------- |
| `fadrique-de-toledo-film-16x9.mp4`  | 81.0 s master, 1280×720, AAC                                    |
| `fadrique-de-toledo-film-9x16.mp4`  | vertical cut for social (centre crop)                                         |
| `video.en.vtt`                      | captions (also in `public/media/fadrique-de-toledo/`)                         |
| `transcript.txt`                    | narration text                                                                |
| `poster.jpg`                        | poster frame, beat 3: its frame falls on shot 3, Fadrique at the rail off Cape Verde, no caption on it (also `src/assets/legends/fadrique-de-toledo/video-poster.jpg`). Beat 4 was tried first, but its frame carried the place caption. |
| `contact.jpg`                       | contact sheet, one frame every 2.5 s                                          |

`stills-contact.jpg` (in this folder) shows the twelve stills used and the character sheet.

Story-mode loops (`public/media/fadrique-de-toledo/loop-<chapter>.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| challenge (The Challenge) | 6 | Painted animation of an early seventeenth-century sugar mill among cane fields at dusk, where African men and women cut cane, drive oxen at the roller mill and tend copper kettles while two figures stand at the field's edge looking toward wooded hills. | webm 0.51 MB, mp4 0.47 MB |
| odds (Against the Odds) | 30 | Painted animation of a long line of galleons under full sail leaving a low whitewashed walled city on a narrow spit of land for the open sea on a clear winter morning. | webm 0.42 MB, mp4 0.39 MB |
| moment (The Defining Moment) | 4 | Painted animation of a great fleet of sailing ships standing into a broad bay under towering clouds, towards a small whitewashed town with a church on a green bluff and low shore batteries below it. | webm 0.30 MB, mp4 0.30 MB |

The Beginning (Naples, Cape St Vincent 1621) and The Legacy (Maíno's painting, St Kitts, the 1634 refusal) have no loop: no shot shows the former, and the only Legacy-adjacent shot (7, the baton and the sealed letter) is 4.7 s after trimming, too short for a 7-second loop, and shows an object rather than what the chapter tells.

## Likeness

The legend's portrait is a crop of Juan Bautista Maíno's *Recapture of Bahía* (finished after Fadrique's death). Only the face was cropped from it (`check/face.jpg`: forehead to beard, no collar, sash, yellow doublet or tapestry), uploaded as media `4e982f7c-cf62-4c43-a1c3-dfb7d6eaf60d`, and passed as an image reference for the character sheet (`stills/charsheet.png`). The sheet follows the script's Character sheet (a man of about forty; dark moustache and pointed beard; dark doublet, white collar, gorget, red sash, baton, boots, broad-brimmed hat). The sheet was the reference for every still; for still 3 the face crop was passed again, and still 5 was retaken with still 3 as the face reference. Maíno's composition is not used anywhere. The face is an AI interpretation guided by a posthumous painting, not a likeness; the film is labelled an AI-generated dramatization at the start and on the end card.

## Credits used: about 192 (budget about 190–210, stop line 220)

The Higgsfield account was shared with other film runs at the same time, so the figures are my own per-job ledger checked against the prices in the transaction list (stills were billed 2 credits each in this session; Kling std 1.5 per second; music 12.21 for this job).

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines (one submission hit the 6-job limit and was resubmitted; nothing was charged for the refused one) | ≈ 7 (0.7–1.5 a line in the transaction list) |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 2 |
| Stills | same | 12 + 5 retakes | 34 |
| Shots | Kling 3.0 std, silent | 12 + 1 re-animation, 91 s in all | 136.5 |
| Music | ElevenLabs Music v2.5, 84 s instrumental | 1 | 12.2 |
| **Total** | | | **≈ 192** |

Had stills been billed at the playbook's 3.5, the total would be about 218, still under the stop line. No Seedance shot (cost).

## Job ids

- Narration: vo1 `653ee2b1-00b2-40a9-8227-4fc1d1c3d17c`, vo2 `09d7fe75-64fc-481c-bfd4-7d3b814a7b13`, vo3 `cd7fcd74-316a-405a-9133-5c9102607ed2`, vo4 `95ea30c1-d240-496c-82f1-393e8448c5f5`, vo5 `34de1f9f-471a-456b-84f2-6d687c7b3c5e`, vo6 `89934547-b0e1-4bdf-8be1-7303f9d95106`, vo7 `240500fe-6abe-40b5-a818-eeb0c340c3b1`.
- Character sheet: `6578ca78-669e-43ab-bb0f-131d67170bac`.
- Stills used: 1 `08ff8b5e-5fa0-4fe6-9d47-ca96217fdfd5`, 11 `5b1d7c23-ed23-4095-b2f1-7c31d7136e3e`, 2 `e074c0e6-fc75-4036-a47e-57128e81a847`, 21 `dc4c05ad-985f-44f8-bbf7-80b1e7e60c9c`, 30 `0b2bbf35-f23e-49ce-9515-cfcc6473d3f1`, 3 `1013156d-1b8a-4aa1-a9d6-9650aea662d7` (retake), 4 `30260090-96f7-440d-973c-84ddcb8e3edb`, 5 `c2a533ee-2004-444e-9132-e07f7ced4bfa` (retake), 6 `8c88bc0a-2399-4d0e-9a18-7801e81ad87d`, 61 `47ff2618-9f83-4c1a-a673-4cb68354e0b3` (retake), 70 `2da9d544-92a6-47ec-9610-6cde722bfe57` (retake), 7 `0aa3e7e8-e795-412d-9d45-0a86d1fa14ed` (retake).
- Stills rejected (kept as `stills/*-take1.png`): 3 `abcdedc8-df3c-4ca5-ac2f-7abd9e666887`, 5 `a7f33988-88a1-49ab-a093-03a88717fce2`, 61 `68ee090b-ae73-4643-bf19-3e2254c3372a`, 70 `e7d26529-b318-416b-8bbb-5916f83116c6`, 7 `e6890eb3-7c17-419d-a3e7-ffff81e087be`.
- Shots: 1 `db5f1bdd-2b7c-4b3b-a5c9-b99cb2c5f432`, 11 `916c5784-5cf2-48ae-af98-c840324c62d0`, 2 `97611b62-5e76-42d0-b7ec-1dfcf92f9895`, 21 `399ec4f8-ded2-4367-bc02-494c3fc367f2`, 30 `564b7e15-44bf-49d2-a341-fa894199e8f8`, 3 `e783e406-fc99-4bb4-a03a-decc14a9b45b` (re-animation; first take `6f5d3e3f-ccc5-4356-966f-d58b74330228` kept as `shots/3-take1.mp4`, not used), 4 `86870451-de41-4404-ba46-ee5ee89e9cba`, 5 `b4d28628-ce06-42d8-9e08-d86b3cf0d8b7`, 6 `9b6d5115-537a-49ad-97b1-ec88cc3a52ac`, 61 `c5b5fd8f-ce4f-440a-bd95-f9ee7224cb99`, 70 `cd3cebfd-9302-4a3f-ab9a-44a0436ce123`, 7 `e1b16ba5-96cf-4a7a-af80-5f82abfac014` (original kept as `shots/7-raw.mp4`; `shots/7.mp4` is it from 2.3 s on, see below).
- Music: `e60249d9-1474-4be4-a4d9-ea053068feb4`.

## Shot plan

| Beat | Shots | What they show |
| ---- | ----- | -------------- |
| 1 Hook | 1, 11 | Dutch ships at anchor below the town on its bluff, rowing boats going ashore; the upper town with small Dutch soldiers walking its wall (second angle of "seized Salvador") |
| 2 Two crowns | 2, 21 | engraved map with the arms of Castile-León and Portugal under one crown; soldiers and sailors embarking at an Iberian quay (second angle of "raised an armada") |
| 3 Cádiz to Cape Verde | 30, 3 | galleons leaving Cádiz in line; Fadrique at the rail off dry volcanic islands as a second squadron sails in |
| 4 Bay of All Saints | 4 | the combined fleet standing into the bay towards the town and its shore batteries |
| 5 Surrender | 5 | Dutch soldiers walking out of a town gate between ranks of Iberian troops, Fadrique watching at the right; nobody kneels, no tapestry |
| 6 The other side | 6, 61 | the sugar mill and cane fields, African men and women at work, two figures looking towards the wooded hills; a group of Portuguese officers apart on the waterfront (second angle of "Portuguese commanders felt…") |
| 7 Legacy | 70, 7 | soldiers of several kingdoms side by side on the rampart above the bay (second angle of "a joint Iberian victory"); the baton and a sealed letter on a table in a dim winter room |

## Retakes and why

- **Still 3** (Fadrique at Cape Verde): the face was thin and unlike the character sheet, and a distant ship had a small orange pennant. Retaken with the face crop passed again and bare mastheads asked for; the retake matches the sheet.
- **Still 5** (the surrender): the commander's face was thinner than in still 3. Retaken as an edit of the first take with still 3 as the face reference; the composition is unchanged and his face is now fuller.
- **Still 61** (Portuguese officers): striped flags on the mastheads of the anchored ships. Retaken as an edit with bare mastheads.
- **Still 70** (soldiers on the rampart): small red-and-white pennants on the ships. Retaken as an edit with bare mastheads.
- **Still 7** (baton and letter): the letter was a diamond-flap envelope, a later shape. Retaken as an edit with a folded, wax-sealed letter packet.
- **Shot 3**: in the first animation Fadrique opens his mouth from about 2.5 s on, as if talking or laughing, which reads as invented speech. Re-animated almost locked-off, mouth closed; the new take keeps the face steady throughout.
- **Shot 7**: the candle, unlit in the still, lights itself at about 1.8 s. `shots/7.mp4` is the shot from 2.3 s on (candle lit throughout, 4.7 s); 4.6 s are used (beat 7 plays 1.16× slower).
- **Shot 11**: the slow upward tilt reveals a thin strip beyond the painting's top edge from about 3.5 s; used with a 1.08 zoom.
- **Shot 5**: from about 5 s a Dutch soldier walking towards the camera covers Fadrique; only the first 5.4 s are used (beat 5 plays 1.38× slower).

## Checks made

- Narration lengths checked against word counts (vo1 19 words with spoken dates in 11.1 s; vo4 19 words in 6.8 s, the fastest; the others 1.6–2.3 words per second including pauses between sentences); text word for word from the script's Voiceover column. Leading silence 0.4–0.5 s on every line, none cut.
- Every still viewed at full frame before animation, and zoomed where flags might be (1, 3, 4, 61), against the script's "check before animating" column and "Do not show" list: 1620s galleons and armed merchant ships with high sterns, no 18th-century ships; no tricorns or uniform coats; no red-and-yellow flag; no legible text anywhere (the map in still 2 has no lettering); Dutch soldiers shown upright and orderly as a historical force, not caricatured, no kneeling, no tapestry, no keys; no sack, no church silver, no execution; no bodies, blood or close fighting anywhere; African men and women at the mill painted as individuals at work, no whips, chains, punishment or overseer; no Olivares and no trial in beat 7; Meneses not identified (the officers in 61 are generic and at a distance).
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`), plus extra frames where something moved: shot 3 (face strip over 7 s, both takes), shot 5 (3.5–6.2 s), shot 7 (candle, 0.5–3 s), shot 11 (top edge, 3.5–5.2 s).
- Built film checked on `out/contact.jpg`: every shot appears once and in order (1, 11, 2, 21, 30, 3, 4, 5, 6, 61, 70, 7), captions readable, the disclosure at the start, the end card at the end; 81.0 s. The poster frame (`out/poster.jpg`, beat 3) was viewed: Fadrique at the rail, no caption or text. The three loops' first frames were viewed (`check/loops.jpg`).

## For the editor to look at

- **Flags.** The brief for this run said no flags, so the script's flag going up over the shore fort (shot list 1) and the Cross of Burgundy / Portuguese royal arms on the squadrons (shot list 3) were left out; the two crowns appear only as the coats of arms on the map (still 2). Still 4 keeps two or three tiny dark pennants without colours or emblems on distant mastheads.
- **Breastplate.** The character sheet and every Fadrique still give him a steel breastplate over the doublet, not just the gorget the script asks for (the model added it each time; I did not spend retakes on it). It is half armour, not full armour, but differs from the script.
- **Collar.** The script asks for a stiff flat golilla; the stills show a white turned-down collar.
- **The fleet in still 4** looks larger than 52–62 ships (the script asks only that it is not countable); please judge whether it overstates.
- **Cádiz (still 30)**: a low white city with flat roofs and a slender tower; it may read as North African to some eyes. Not a documented view of the 1625 city.
- **Salvador (stills 1, 11)**: an imagined 1620s town; the church in still 11 has a domed bell tower and what may be a small clock face, and some houses have balconies — plausible but not documented.
- **Shot 6**: cane cutters raise their machetes high while cutting; it is a work movement, not a threat, but check it at full speed.
- **Beat 5** shows the Dutch leaving the gate (30 April); the narration's entry on 1 May is not shown separately.
- **Beat 7** names his refusal, his punishment and his death; only the baton and a sealed letter are shown (the script's shot list), nothing of a trial or Olivares.
- Fadrique's age is disputed (born 1580 or about 1589); he is painted at about forty, as the script asks.
- The voice and the music were not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
