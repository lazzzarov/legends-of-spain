# Francisco Arias de Bobadilla film — production log

"The Night the Water Froze". Made 3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build francisco-arias-de-bobadilla`.

## Result

| File (in `out/`, not in git)                     | What                                                                 |
| ------------------------------------------------ | -------------------------------------------------------------------- |
| `francisco-arias-de-bobadilla-film-16x9.mp4`     | 78.2 s master, 1280×720, AAC                                         |
| `francisco-arias-de-bobadilla-film-9x16.mp4`     | vertical cut for social (centre crop)                                |
| `video.en.vtt`                                   | captions (also in `public/media/francisco-arias-de-bobadilla/`)      |
| `transcript.txt`                                 | narration text                                                       |
| `poster.jpg`                                     | poster frame, beat 4: the soldiers round the fire by the church at Empel, no caption on it (also `src/assets/legends/francisco-arias-de-bobadilla/video-poster.jpg`) |
| `contact.jpg`                                    | contact sheet, one frame every 2.5 s                                 |

`stills-contact.jpg` (in this folder) shows the ten stills used and the character sheet.

Story-mode loops (`public/media/francisco-arias-de-bobadilla/loop-*.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| challenge (The Challenge) | 3 | Painted animation of water pouring through a breach in an earthen river dyke into flat green fields, with small figures digging at the gap and three single-masted river boats moored alongside under a grey sky. | webm 0.40 MB, mp4 0.38 MB |
| odds (Against the Odds) | 4 | Painted animation of cold, cloaked soldiers in round helmets huddled around a small fire beside a plain brick village church on a rise, one passing a crust of bread to another, with pikes stacked behind them and still floodwater all around. | webm 0.36 MB, mp4 0.32 MB |
| moment (The Defining Moment) | 6 | Painted animation of a long line of pikemen, seen from behind, walking out across frozen floodwater at dawn while three distant sailing boats move away along a strip of open water, with a brick church tower among frosted trees. | webm 0.32 MB, mp4 0.30 MB |

Three loops, not four: The Beginning (Madrid, Milan, Mons 1572) and The Legacy (the Armada, the Council of War, 1892) are not pictured in any shot. The trench and panel (shot 5) belongs to Against the Odds, but a loop of it would show the tradition without its on-screen caption, so it was not used.

The folder `src/assets/legends/francisco-arias-de-bobadilla/` did not exist (the legend has no portrait file); it was created only to receive `video-poster.jpg`, as `film.py loops` expects.

## Likeness

No verified likeness of Bobadilla exists and the legend has no portrait file (the only candidate image was rejected for lack of provenance; see the legend's `media` note and `../research.md`). The character sheet (`stills/charsheet.png`) was made from the script's Character sheet alone, with a generic face, and used only as a costume and style reference. He appears in one shot only (2), seen from behind on the dyke. In the still his head is turned in lost profile (beard and the tip of the nose visible, no eye or face); in the animation he stays with his back to the camera throughout. Every other shot shows the tercio as anonymous soldiers. The film is labelled an AI-generated dramatization at the start and on the end card.

## Credits used: about 180 (budget about 190–210, stop line 220)

The Higgsfield account was shared with other film runs at the same time, so the figures are my own ledger of per-job prices read from the transaction list. Stills were billed **2** each throughout this run (not 3.5); Kling std 1.5 per second; narration and music are the transaction amounts at my submission times (narration interleaved with other runs, so ±1).

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines (first submissions hit the shared 6-job limit; nothing was submitted or charged for those; resubmitted) | ≈ 6.3 |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 2 |
| Stills | same | 10 + 10 retakes/edits | 40 |
| Shots | Kling 3.0 std, silent | 11, 80 s in all, no re-animations | 120 |
| Music | ElevenLabs Music v2.5, 82 s instrumental | 1 | 11.92 |
| **Total** | | | **≈ 180.2** |

No Seedance shot: the film needs no fast motion, and its cost was not justified.

## Job ids

- Narration: vo1 `c0ba4121-e4e3-4c06-9a34-9e66be4855c0`, vo2 `81c78273-25d3-43ce-9a12-70e4ae757402`, vo3 `88d419e5-cd83-4b14-9f9b-0169beb37895`, vo4 `2d6cb0e5-58ad-4aae-a190-5503bbe7be06`, vo5 `34a44ecb-e1aa-42a9-a88a-ee6ed12f6041`, vo6 `3ad6e963-bf81-4362-a2ae-ce4d99c70399`, vo7 `6e108d36-fae7-44a4-ab91-2dd77385fd7d`. Line 5 had 1.6 s of trailing silence; it was cut to 6.85 s locally (`audio/vo5-raw.wav` is the original).
- Character sheet: `3c65299c-9b43-44ba-9d1d-c5420efe1784`.
- Stills used: 1 `2afa5516-416d-49f5-9a9c-db7c47777566`, 2 `677f6e83-1481-42ef-8910-0d4c5b848069`, 21 `22cf5f6d-d7e3-4348-bfd6-7783373379fc` (second retake, simplified), 3 `57cad5c1-8e27-4917-9f6c-a04d5fd4ee0b` (edit of take 1), 4 `195a68d8-caff-4d20-9080-d75f7196f928` (edit of the first retake), 5 `72e8c715-5060-4268-927a-f071734be711` (retake), 61 `6d9078e6-fe06-4e48-b045-c87912a44664` (retake), 6 `4ccef0eb-2c7b-4c98-9fbe-03173b5702b5` (edit of the first retake), 71 `9a7ac8fe-9cdf-4498-8307-92099d3586d8`, 7 `62c3e75e-c535-48f3-b723-b252c5dbe556`.
- Stills rejected (kept as `stills/*-take*.png`): 21 `fe1d3568-8cf6-4325-9039-a25ce88250fa`, `284c9950-e0e4-4619-892e-600aa1449595`; 3 `2961f6f3-9d99-4e8b-ae8b-e785f2d48c9f` (take 1, used as the base of the edit), `6a5dd5b9-33ad-42e8-8cb6-14b5f64dccf9`; 4 `29610035-a5ed-4331-b242-3cca42bd1035`, `b190f599-5d6f-4501-bbc6-cfa971b3ff77` (base of the edit); 5 `75c8cb09-44e9-4d77-acc1-ecc0e49d0f1d`; 61 `b41eb61b-b0df-452f-a2e2-c17205ff7e35`; 6 `fe2cba88-85dc-4cd3-93fb-0dbc92ab2d61`, `7037e4ee-ec0a-4c36-b9a9-bafd7e23a375` (base of the edit).
- Shots: 1 `59e08df9-87fc-4173-b861-8cdbe040268c`, 2 `7fa16ed8-a093-482e-a1bf-085de4f90f82`, 21 `28152471-acca-40c8-b334-2207b49e6210`, 3 `8f109771-11df-4e04-8ef2-227e50f8c178`, 4 `6711fae0-3adf-4ef6-82b9-2080077e3279`, 5 `44c47446-6cb3-4b90-95f1-c910458e7da8`, 61 `7a2e57b1-d5ea-460d-965b-a9f0a7d79189`, 6 `61933e7d-4527-457e-8eed-6e0b89607011`, 71 `1651717f-0870-4cef-bba7-16b06f2472e0`, 7 `bd44610a-a219-49a1-ba87-8006200da890`.
- Music: `ba6516e7-ce37-4798-a430-cf6eaba8700e`.

## Shot plan

| Beat | Shots | Notes |
| ---- | ----- | ----- |
| 1 | 1 (9 s) | the column on the dyke (script shot 1) |
| 2 | 2 (8 s), 21 (6 s) | Bobadilla from behind watching the crossing (script shot 2); 21 is a closer angle of the same crossing: a barge of pikemen poled across the Maas |
| 3 | 3 (8 s) | the breached dyke and river craft (script shot 3) |
| 4 | 4 (10 s, played 1.03× slower) | soldiers by the brick church, floodwater all round, masts far off (script shot 4); one shot instead of two, since 10 s covers the 10.3 s line |
| 5 | 5 (8 s) | hands lifting a mud-covered panel by lantern light, image never readable; tradition caption on screen (script shot 5) |
| 6 | 61 (8 s), 6 (10 s) | 61: night, the frost forming, river vessels hoisting sail and poling out (what "fearing his ships would be frozen in, Hohenlohe pulled back" says); 6: dawn, a line of pikemen walking out across the ice, ships far away under sail, no combat (script shot 6) |
| 7 | 71 (7 s), 7 (6 s) | 71: the frozen landscape and empty church with footprints leading away (the documented escape, no people, no light effects); 7: the engraved map of two rivers and the island, then the end card (script shot 7). The "ice dissolving into the map" is the build's dissolve between the two shots. |

## Retakes and why

- **Still 21** (the barge): take 1 had arquebuses with locks that read as flintlocks (on the script's do-not-show list). Take 2, with the guns shouldered and locks "hidden", still showed cock-like locks. Simplified on the second retake: pikemen only, no firearms.
- **Still 3** (the breach): take 1 had small grey pennants on the mastheads. A fresh retake again had pennants and, worse, showed the water running from the fields into the river (the wrong way). Take 1 was then edited (image-to-image, same composition) to bare mastheads; the edit is used.
- **Still 4** (Empel): take 1 had an English-looking church with battlements and two guns on the ground with flintlock-style locks. The retake (Dutch brick church with a short spire, no guns on the ground, bread shared) had a fence with twisted wire that read as barbed wire; that image was edited to remove the fences (reeds instead).
- **Still 5** (the panel): take 1 had a glass "hurricane" lantern with a wire cage and a D-handled spade, both later than the 1580s, and the soldier wore plate arm defences while digging. Retaken with a pierced lantern with horn panes, a plain spade, bare hands and wool sleeves.
- **Still 61** (night, the ships): take 1 had pennants and an illegible painter's signature in the bottom-right corner. Retaken.
- **Still 6** (dawn on the ice): take 1 had square-sailed, cog-like ships held by lines on the ice (not leaving), a red pennant, and breath clouds at mouth height that could read as musket smoke. The retake (ships under sail in a lane of open water, no smoke, faces away) had a small red-and-white pennant on one masthead; edited out.
- **Shots**: none re-animated; none trimmed. All shots used at full length except as the build fits them to the beat.

## Checks made

- Narration lengths checked against word counts and silences (lines read with spoken dates at about 2–2.5 words per second; line 5's trailing silence trimmed); text word for word from the script's Voiceover column.
- Every still viewed at full frame before animation, and zoomed where flags, gun locks, fences or marks might be, against the script's "check before animating" column and "Do not show" list: no legible text (the map has no lettering); no flags at all (see below); pikes and matchlock-era dress, plain morions and brimmed hats, no buff coats or broad lace collars; small single-masted river craft with leeboards, no ocean-going warships; a plain brick village church; hunger and cold shown by the empty pot, the shared crust and huddled men, no bodies; the panel's picture never readable, no halo, glow or light beam; no combat on the ice; no apparition or heavenly light anywhere; no Armada, hanging or Aragon imagery.
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`), plus extra frames of shot 2 (to confirm the commander never turns his face to camera) and of shot 5's corner.
- Built film checked on `out/contact.jpg`: every shot appears once and in order (1, 2, 21, 3, 4, 5, 61, 6, 71, 7), captions readable, the disclosure at the start, the end card at the end. The poster frame (`out/poster.jpg`) and the three loop first frames were viewed; none carries a caption.

## For the editor to look at

- **Flags.** The brief for this run said no flags, so none are shown, although the script's shot list allowed a Cross of Burgundy (shot 1) and an orange-white-blue States flag (shot 3). If you want either, it is a new still and a new shot.
- **Tiny pennants.** After the edits, the remaining distant boats in stills 4 and 61 may still carry a speck of a plain pennant at the masthead; they are a few pixels wide and colourless.
- **Shot 6 and the two accounts.** The pikemen walk out across the ice in the direction of the departing boats, as the script's shot list asks. There is no fighting, but a viewer may read the direction of march as the "attack across the ice"; the narration over it gives both accounts.
- **Shot 2**: in the still the commander's head is in lost profile (tip of the nose and beard visible); in the animation he stays with his back to us. The hat changes shape slightly during the shot (brim narrows).
- **Morions.** The script allows 1580s morions; some soldiers in stills 1, 4, 21 and 6 wear morions with a slight comb or ridge. I judged these acceptable for the 1580s.
- **Shot 7** (the map) pulls back far enough to show the parchment's edge on a brown ground in its last second; the end card follows at once.
- **Empel church.** The church is a generic Dutch brick village church; no attempt was made to match the real 16th-century church of St Landelinus (rebuilt elsewhere in 1949).
- **Shot 61** shows Dutch sailors only, prompted as plain 16th-century dress; Hohenlohe himself is not shown.
- The voice and the music mix were not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
