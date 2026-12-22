# Francisco de Sarmiento film — production log

"The Offer at Castelnuovo". Made 2 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build francisco-de-sarmiento`.

## Result

| File (in `out/`, not in git)                 | What                                                         |
| -------------------------------------------- | ------------------------------------------------------------ |
| `francisco-de-sarmiento-film-16x9.mp4`       | 70.2 s master, 1280×720, AAC, −16 LUFS                       |
| `francisco-de-sarmiento-film-9x16.mp4`       | vertical cut for social (centre crop)                        |
| `video.en.vtt`                               | captions (also in `public/media/francisco-de-sarmiento/`)    |
| `transcript.txt`                             | narration text                                               |
| `poster.jpg`                                 | poster frame, beat 1, the garrison watching the fleet (also `src/assets/legends/francisco-de-sarmiento/video-poster.jpg`) |
| `contact.jpg`                                | contact sheet, one frame every 2.5 s                         |

Story-mode loops (`public/media/francisco-de-sarmiento/loop-*.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| odds (Against the Odds) | 21 | Painted animation of ragged soldiers shovelling earth and carrying baskets to patch an old town wall, watched from behind by their commander while townspeople look on from a doorway. | webm 0.59 MB, mp4 0.57 MB |
| moment (The Defining Moment) | 6 | Painted animation, seen from behind, of a wounded horseman in a breastplate leaving a rope hanging on a castle wall and riding into dust and smoke, with faint ranks of soldiers in the haze. | webm 0.36 MB, mp4 0.38 MB |
| legacy (The Legacy) | 7 | Painted animation of two plain soldiers with raised hands swearing an oath before a notary writing at a table and a listening magistrate, in a whitewashed room. | webm 0.21 MB, mp4 0.21 MB |

Three loops, not four: the loop filter needs at least 6 s of source, and no 6 s shot truly shows The Beginning or The Challenge (shot 2, the town, is 5 s).

Poster: beat 4 (the council) was tried first, but its frame carried the half-faded caption; beat 6 (the rider) was tried next, but at that frame the rope seems to end at his hand, as if he were taking it. Beat 1 was chosen.

## Likeness

No verified likeness of Sarmiento exists and the legend has no portrait file (see the `media` note in the legend). The character sheet (`stills/charsheet.png`) was made from the script's Character sheet alone, with a generic face, and was used only as a costume and style reference. In every shot where he appears (21, 4, 6) he is seen from behind, his face never shown. The film is labelled an AI-generated dramatization at the start and on the end card.

## Credits used: about 195 (budget about 180, stop line 220)

The Higgsfield account was shared with other film runs at the same time, so the transaction list cannot be split by film; the figures below are the per-job prices the transaction list shows (Nano Banana Pro 3.5 per still, not the 2 the playbook assumed; Kling std 1.5 per second), and the music and narration prices are estimates from the playbook.

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines | ≈ 5 (estimate) |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 3.5 |
| Stills | same | 11 + 4 retakes | 52.5 |
| Shots | Kling 3.0 std, silent | 11 + 1 re-animation, 82 s in all | 123 |
| Music | ElevenLabs Music v2.5, 72 s instrumental | 1 | ≈ 10.5 |
| **Total** | | | **≈ 195** |

No Seedance shot (it would have pushed the film past the stop line). The over-run against 180 comes from the still price (3.5, not 2: +23) and one re-animation.

## Job ids

- Narration: vo1 `afdca4c4-a38d-4172-9030-14ae5264e137`, vo2 `77fe6895-b349-4dc0-96e8-b8ef4900fd74`, vo3 `1e3b4406-f0c2-4612-82c6-285109b40370`, vo4 `ec54e397-e1e6-4aa7-a85e-d7871b4fcdb6`, vo5 `083bdbbc-c18a-4168-a8e0-d8db27c08665`, vo6 `362adf5c-3e38-4b87-a065-3a9883b5b9bf`, vo7 `cf023d2d-3c84-496a-a350-128740e2627b`.
- Character sheet: `525e95bf-33e0-4279-93e6-9c310978af28`.
- Stills used: 1 `bc684a28-0087-4ef6-a931-3ff3430a2702` (retake), 11 `0b8e33d1-fe69-4732-8d87-2d693b47a4ff` (retake), 2 `d125ff1f-0b18-44ca-860c-2c9e5e8fb459`, 21 `e664fba1-bd1b-4568-8982-fe54201abffd`, 3 `8868aaea-d218-499e-abdc-9dcaa4b1ca3a`, 4 `1c56189d-2607-41ae-87f3-4e39eb7a8b02` (retake), 5 `c3d4d0b3-53e7-478d-bc25-62d7fc3cfd3d`, 61 `2258b6af-63b8-46c4-b738-47e98891416c`, 6 `25e7f46c-d4d9-4f9a-a43b-f5490ae95d7f` (retake), 7 `c069c11b-3c85-4405-bb7b-8ca0f3b76785`, 71 `081deec9-73f7-4625-9074-09ba33c7c5fc`.
- Stills rejected: 1 `d2392535-2648-4571-b57f-fac59df8e140`, 11 `ba4e3d78-2677-4325-82b8-8e9a7ef001e0`, 4 `842df8d0-2a1f-46f0-99ce-d96b4c55dafe`, 6 `334347af-cdbd-4e83-9db7-9395aa1c84bd` (kept as `stills/*-take1.png`).
- Shots: 1 `07cb6434-4424-4ec6-a1a7-de21c469c67b`, 11 `a0fbbdc4-621a-48a4-ad16-51533b177361`, 2 `53f6086a-b753-45e3-a56f-d5dc619d6fab`, 21 `b94c0a46-8e68-4f0b-9122-acede4d5966a`, 3 `907c19d2-c287-478b-a07f-b5bab0ad08b0`, 4 `60429ae7-85c6-4331-8d02-53c8ea9491bc`, 5 `46c238e0-57c3-4b79-9705-75fccfc823e7`, 61 `3a27d24c-ed54-4da1-84ea-00cbc61aaf86`, 6 `ee7ce8d0-edfc-4719-904e-e68d9a2cd390`, 7 `699a2c10-6639-447b-a097-fafb4396e3ae`, 71 `91b74941-5e13-4946-a77b-edca9edaa051` (re-animation; first take `503e4e21-7b5a-440d-94c3-81078fb2f299` kept as `shots/71-take1.mp4`, not used).
- Music: `f3bc918d-1d03-4506-9a19-1aa31089616d`.

## Retakes and why

- **Still 1** (the letter): the galleys flew red flags with emblems, and the ships read as caravels. Retaken with oared galleys, bare mastheads.
- **Still 11** (garrison on the rampart): small red pennants on the ships again, and brimmed, ridged helmets close to the banned morion. Retaken with kettle hats and round skull caps, matchlock arquebuses, no flags.
- **Still 4** (the council): every captain had the same face (the character sheet's), which read as clones. Retaken with seven clearly different men; Sarmiento still with his back to the viewer, at the same level as the others.
- **Still 6** (the rope and the rider): his helmet was a combed morion with an upturned brim, on the script's do-not-show list, and the janissaries were too close. Retaken with a smooth round open helmet and the janissaries pushed far back into the haze.
- **Shot 71** (the page): in the first animation a bold black, modern-looking ink stroke appeared within one second and a second inkwell appeared at the end. Re-animated; the new take only adds a small brown scribble in the same unreadable style as the page.
- **Shot 11**: the push-in runs past the soldiers into open water after about 4.5 s; only the first 4.2 s are used (beat 1 plays 1.11× slower).

## Checks made

- Narration lengths checked against word counts (2.1–2.6 words per second); text word for word from the script's Voiceover column.
- Every still viewed at full frame before animation, against the script's "check before animating" column and "Do not show" list: no legible text (the letter's outside is blank; the notary's page is unreadable scribble), no flags on the final stills, medieval curtain walls and round/square towers only (no star forts), higher ground overlooking the town in still 2, one departing boat and no relief fleet in still 3 (the far line is the arriving fleet), the council shown as a ring with nobody speaking, no bodies or wounds beyond a bandage, Sarmiento's face never shown, the Ottoman force seen only as distant galleys, distant guns and faint janissary ranks in white felt caps.
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`).
- Built film checked on `out/contact.jpg`: every shot once and in order, captions readable, disclosure at the start, end card at the end.
- The loop filter was tested on a 6-second shot before choosing loops (it needs at least 6 s of source).

## For the editor to look at

- **Helmets.** The final stills avoid combed morions, but several soldiers (stills 1, 5, 21 background, 11) wear brimmed kettle hats or cabasset-like helmets with a slight ridge. I judged these acceptable for the 1530s; please confirm.
- **Shot 11**: two arquebuses show wisps of smoke near the muzzle (meant to be the match cord); it could read as guns having just fired.
- **Shot 6 and the moment loop**: in the first seconds the rope seems to run to the rider's hand; it swings free as he rides off. The film reads correctly, but the loop's first frame (`loop-moment.jpg`) is ambiguous.
- **Still 61**: the rope's end is frayed, which might suggest a cut rope.
- **Still 7**: the casement window is plain glazed panes, which looks a little modern.
- **Still 4**: one captain has a red facial scar; not a wound in the action, but noted.
- **Ottoman ships** were prompted as 1530s oared galleys and galliots with lateen sails, checked by eye only, not against a named source; janissary dress (tall white börk) likewise.
- **Beat 7** follows the script's shot list (the sworn testimony and the page) while the narration speaks of the dead and the captives; nothing of the captivity is shown, as the do-not-show list requires.
- The voice was not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
