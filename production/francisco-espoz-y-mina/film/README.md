# Francisco Espoz y Mina film — production log

"Behind the Lines". Made 22 December 2026 from the approved script (`../video-script.md`; its header still reads "draft, awaiting the editor's approval", but the editor approved script and budget for this run), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build francisco-espoz-y-mina`.

## Result

| File (in `out/`, not in git) | What |
| ---------------------------- | ---- |
| `francisco-espoz-y-mina-film-16x9.mp4` | 80.6 s master, 1280×720, AAC |
| `francisco-espoz-y-mina-film-9x16.mp4` | vertical cut for social (centre crop) |
| `video.en.vtt` | captions (also in `public/media/francisco-espoz-y-mina/`) |
| `transcript.txt` | narration text |
| `poster.jpg` | poster frame, beat 4: its frame falls on shot 41, the freed Spanish and British prisoners walking up the mountain road, no caption (also `src/assets/legends/francisco-espoz-y-mina/video-poster.jpg`) |
| `contact.jpg` | contact sheet, one frame every 2.5 s |

`stills-contact.jpg` (in this folder) shows the eleven stills used and the character sheet.

Story-mode loops (`public/media/francisco-espoz-y-mina/loop-<chapter>.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| challenge (The Challenge) | 2 | Painted animation of seven Navarrese countrymen with muskets on a grassy hillside above a stone village, six of them facing a sturdy man in a brown jacket, red sash and dark cloak as the wind moves their clothes. | webm 0.42 MB, mp4 0.29 MB |
| odds (Against the Odds) | 3 | Painted animation of a guerrilla customs post on a mountain road, where a clerk at a wooden table writes in a ledger beside stacks of coins as a muleteer pays, a mule train waits and armed guerrillas in red sashes stand by. | webm 0.48 MB, mp4 0.40 MB |
| moment (The Defining Moment) | 4 | Painted animation of guerrillas with bayoneted muskets hidden among rocks and ferns on both slopes of a wooded pass before dawn, watching an empty road while lantern lights approach far down the valley. | webm 0.22 MB, mp4 0.25 MB |
| legacy (The Legacy) | 7 | Painted animation of a night road under the moon, where a bareheaded commander in a dark greatcoat watches three officers walk away with a lantern while his soldiers stand silent, a low bastioned citadel on the horizon. | webm 0.36 MB, mp4 0.32 MB |

The Beginning (Idocin, Jaca 1809) has no loop: no shot shows it.

## Likeness

The legend's portrait (`portrait.jpg`, anonymous, c. 1815–1823, Museo del Romanticismo) was cropped to the face (`check/face.jpg`: hair to lips and part of the chin, a sliver of embroidered collar; no medals), uploaded as media `716c0201-f8c7-47a7-8010-062d0da6cd7c`, and passed as an image reference for the character sheet and the two stills where Espoz is the subject (2, 7). The sheet (`stills/charsheet.png`) follows the script: about 28, dark hair, long side whiskers, short brown jacket, red sash, breeches, leggings, rope-soled sandals, cloak, flintlock. The face is an AI interpretation, not a likeness; the film is labelled an AI-generated dramatization at the start and on the end card.

## Credits used: ≈ 199.6 (hard ceiling for this film 210)

The account was shared with another film run at the same time (and auto-topped-up by 363 at 19:32), so the figures are my own ledger of per-job prices read from the transaction list. Balance at start 512.13. Stills were billed **2** each; Kling std 1.5 per second. Narration lines were interleaved with the other run's (0.6–1.2 each), so that line is ±0.5.

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines (3 first submissions hit the shared 6-job limit; nothing submitted or charged; resubmitted) | ≈ 6.5 |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 2 |
| Stills | same | 11 first takes + 5 retakes/edits | 32 |
| Shots | Kling 3.0 std, silent | 11 + 2 re-animations, 98 s in all (one submission refused as "out of credits" with 347 in the balance; nothing charged; resubmitted) | 147 |
| Music | ElevenLabs Music v2.5, 83 s instrumental | 1 | 12.07 |
| **Total** | | | **≈ 199.6** |

No Seedance shot (cost; no fast motion needed).

## Job ids

- Narration: vo1 `b3420c94-88e4-4451-88ca-30dad9064778`, vo2 `6dc95198-38e5-421d-9822-75c2549e0995`, vo3 `baa10610-ba34-41f7-8467-ede6cf3da7ba`, vo4 `23499705-b512-48b0-a2a2-e7f453fac01f`, vo5 `daf78bb5-a9e3-4eee-bdf9-3583449f4111`, vo6 `8b0f4484-97ff-4d57-83eb-b265d05beade`, vo7 `cd290653-e62e-4b16-b0c1-d83f4d227350`. vo3 had 2 s of trailing silence, cut to 9.75 s; vo7 had two long pauses (1.7 s and 1.9 s), shortened to about 0.7 s each by cutting inside the silences (11.38 s). Originals kept as `audio/vo3-raw.wav`, `audio/vo7-raw.wav`.
- Character sheet: `ed35bfb0-a759-4ac5-b811-da4ce16236b6`.
- Stills used: 1 `9ba4a36b-4397-4fc0-b43e-03d68ce63792`, 2 `0edcac34-5b06-4a8f-9153-da5989958d63`, 3 `12bd0959-8f10-4023-8118-07d1dfacd213`, 31 `c1fa159b-b34c-4384-9288-15ab42a53286` (edit), 4 `e1dc013b-e24c-4fe3-806b-bd1ea85d6402`, 41 `ea6468d1-4594-45f7-a6d0-87690f75bf82` (edit), 5 `a458313c-8053-4e7a-a988-43b2eca78676`, 6 `e1831ee4-2df0-41cf-babf-391942fa7d4d` (edit), 61 `477c6ac2-e4d9-4d9d-8c3a-72d7dbe4d4f5` (edit), 7 `7d86425e-598b-4366-a426-eff362886a74` (retake), 71 `4d20c9df-711d-4618-9eba-2a9f95fa0f9f`.
- Stills rejected (kept as `stills/*-take1.png`): 31 `c90382e4-af39-49f4-8bf4-2ea544921315`, 41 `f3c2e545-59e1-4041-b9ea-2cf3c9a57343`, 6 `c91ef090-2ffb-4e5a-b689-c5836db25baf`, 61 `5843112b-17c3-405b-8703-452fa36f9c75`, 7 `bac9db27-7422-49aa-af75-00275621ddbc`.
- Shots: 1 `c4090cfc-ec97-4d74-b74d-6407dd3eb2eb` (re-animation; first take `ac185dc4-419c-47d3-9eef-7259e1fd9152` kept as `shots/1-take1.mp4`), 2 `0773d58f-c63f-4308-8a36-da8cb75c0b3b` (re-animation; first take `38872a25-3a8d-4db3-8ac7-c3b09e6f9dfc` kept as `shots/2-take1.mp4`), 3 `8e1862dd-af5a-46bd-aa28-f3f58fcb6a26`, 31 `3041cddc-8353-4497-ae81-0acb8532374c`, 4 `bb681224-deb3-4239-9086-4a35e24b55ed`, 41 `e8f926d1-87db-4db4-9cbc-712f38c631d6`, 5 `6d36bbe3-634a-4b98-b72e-5dcbedcb9790`, 6 `dbaae74f-4ace-48a8-9b6a-1459d75cdcba`, 61 `672bbcd9-cf27-4f5b-a60a-d168e87323f3`, 7 `1cc9743b-b503-4ef4-88b7-bf2ce017d636`, 71 `6f1ea4cf-0f6b-4f5f-a202-df9ce1e0b752`.
- Music: `89959cae-889c-4a77-99f1-c4c356645346`.

## Shot plan

| Beat | Shots | What they show |
| ---- | ----- | -------------- |
| 1 Hook | 1 (8 s, played 1.21× slower) | stone village lane at grey dawn; French line infantry advancing, the young captive led away between two soldiers in the distance, countrymen climbing a wall and running out of the village (script shot 1) |
| 2 Six men | 2 (8 s, 1.18×) | exactly seven men on a hillside above the village, six facing Espoz (script shot 2) |
| 3 Treasury | 3 (6 s), 31 (5 s) | the customs post: clerk, ledger, coins, mule train, guards (script shot 3); 31 a guerrilla field hospital in a farmhouse (second angle of "ran hospitals") |
| 4 Arlabán | 4 (8 s), 41 (7 s) | men hidden on both slopes before dawn, road empty, convoy lanterns far off (script shot 4); 41 the freed Spanish and British prisoners walking up the road, abandoned wagons behind, no bodies (what "around 1,000 … prisoners were freed" says) |
| 5 The other side | 5 (9 s, 1.08×) | priest and mayor handing a folded paper to a courier under the eyes of armed guerrillas, villagers watching warily, a blank notice on a door (script shot 5) |
| 6 Vitoria | 6 (8 s), 61 (8 s) | the script's shot 6 split in two: the allied regular army in lines on the plain, far away, no guerrillas in it; then guerrillas on a ridge watching a French column on a valley road ("pinning down French forces") |
| 7 Pamplona | 7 (7 s), 71 (5 s, zoom 1.06) | night road, a low bastioned citadel on the horizon, three officers walking away from Espoz with a lantern, his column halted, no fighting (script shot 7); 71 a lone rider seen far off from behind on a Pyrenean track ("he fled to France"); then the end card |

## Retakes and why

- **Still 31** (hospital): in take 1 the resting men lay with closed eyes and hands folded on the chest, reading as laid-out dead. Edited: propped up, eyes open, one drinking.
- **Still 41** (freed prisoners): two men wore tricorn hats, out of date for 1811 soldiers. Edited: bareheaded.
- **Still 6** (Vitoria): several flags and colours in the lines and among the horsemen. Edited: all flags removed.
- **Still 61** (guerrillas and French column): three French soldiers stood just below the guerrillas' rocks, and one guerrilla was aiming. Edited: the three removed, the musket lowered, nobody aiming.
- **Still 7** (Pamplona): his soldiers were drawn as French grenadiers (shakos with plates, plumes, white lapels), the citadel as a towered castle, a scribbled painter's signature in the corner, and Espoz in a bicorne that looked Napoleonic. Fresh retake: soldiers in brown coats, red sashes and round hats, a low bastioned citadel, Espoz bareheaded in a plain greatcoat.
- **Shot 1**: in the first animation the countrymen jumped the wall and ran towards the French column from about 2 s, reading as a counter-attack that the narration does not describe. Re-animated (8 s) with them escaping out of the village; the new take has them running towards and past the camera.
- **Shot 2**: in the first animation the six men turned their backs on Espoz and one figure disappeared (count drifting below seven). Re-animated (8 s) almost locked: all seven stay in place, only wind and clouds move (`check/grid-2.jpg`).

## Checks made

- Narration text word for word from the script's Voiceover column; lengths checked (vo1 9.0 s for 18 words with a spoken date; vo4 13.6 s, vo6 15.3 s with natural pauses); trailing and internal silences measured with `silencedetect` before trimming vo3 and vo7.
- Every still viewed at full frame before animation, and zoomed where text, hats or flags might be (`check/z3.jpg` ledger: pseudo-script, unreadable; `check/z4.jpg` round felt hats with a red band, not berets; `check/z6a.jpg`, `check/z6b.jpg` no flags left; `check/z7.jpg`), against the script's "check before animating" column and "Do not show" list: no executions, hangings or shooting of prisoners; no bodies or body count at Arlabán (the still stops before the volley, nobody fires); no muzzle flashes anywhere; French infantry shown as an ordinary 1810 line column, not caricatured; the battle at Vitoria belongs to the regular army, guerrillas are not in its line; no whole people rising; no Carlist berets, kepis or percussion arms; no flags in the stills used.
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`), plus five frames across shots 1 and 2 in both takes (`check/grid-1.jpg`, `check/grid-2.jpg`). Shot 71 shows a thin painted canvas edge at the left, right and bottom as the camera pulls back; the 1.06 zoom crops it out.
- Built film checked on `out/contact.jpg`: every shot appears once and in order (1, 2, 3, 31, 4, 41, 5, 6, 61, 7, 71), captions readable, the disclosure at the start, the end card at the end; 80.6 s. The poster frame was viewed. The four loops' first frames were viewed (`check/loops.jpg`).

## For the editor to look at

- **Repeated faces.** The character sheet leaks Espoz's face onto other men: the three guards at the customs post (3) and the two guerrillas in the square (5) look like him, and so does the guerrilla guiding the prisoners (41). In 5 that can read as Espoz himself pressing the priest and mayor, which the narration supports ("made to inform for him") but does not show in person.
- **Shot 1**: around 4 s a running countryman passes close to the camera; one figure in the background walks along the lane. Javier Mina is the small figure led away between two soldiers, never in close-up.
- **Shot 3** ends drifting onto the empty hillside beside the guards (the last half-second in the film).
- **Still 7**: tiny pen-hatching squiggles on the road at bottom right; illegible, not trimmed.
- **Uniforms** are plausible, not checked against orders of battle: French line infantry with red-plumed shakos (1), British redcoats with crossbelts and Spanish soldiers in blue (41), Espoz's 1814 soldiers in brown coats with red sashes (7). Some guerrillas in shot 1 wear flat cloth caps.
- **The citadel** in 7 is a generic low bastioned fortress, not a drawing of Pamplona's actual pentagonal citadel. The plain at Vitoria (6) and the town on its rise are imagined.
- **Customs post** ledger and steel-nibbed pen on the table: the pen may be slightly later than 1810.
- **Beat 7 shows a rider in a bicorne** (71) while Espoz is bareheaded in 7: the rider is not identified in the picture.
- The voice and the music were not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
