# Blas de Lezo film — production log

"The City That Would Not Fall". Made 3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build blas-de-lezo`.

## Result

| File (in `out/`, not in git) | What |
| ---------------------------- | ---- |
| `blas-de-lezo-film-16x9.mp4` | 78.7 s master, 1280×720, AAC |
| `blas-de-lezo-film-9x16.mp4` | vertical cut for social (centre crop) |
| `video.en.vtt` | captions (also in `public/media/blas-de-lezo/`) |
| `transcript.txt` | narration text |
| `poster.jpg` | poster frame, beat 4: its frame falls on shot 41, the mixed garrison on the rampart, no caption (also `src/assets/legends/blas-de-lezo/video-poster.jpg`). Beat 2 (Lezo on the quarterdeck) was tried first, but its frame carried the place caption. |
| `contact.jpg` | contact sheet, one frame every 2.5 s |

`stills-contact.jpg` (in this folder) shows the eleven stills used and the character sheet.

Story-mode loops (`public/media/blas-de-lezo/loop-<chapter>.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| odds (Against the Odds) | 1 | Painted animation of a Spanish sentry in a white coat and tricorn, seen from behind on a stone bastion between two bronze cannons, watching a great fleet of sailing ships fill the sea beyond the palms on a bright morning. | webm 0.30 MB, mp4 0.32 MB |
| moment (The Defining Moment) | 5 | Painted animation of wooden scaling ladders leaning against the steep sloping stone wall of a fortress in grey dawn mist, each ending far below the parapet, with small dark figures of soldiers in tricorns on the slope behind. | webm 0.11 MB, mp4 0.17 MB |
| legacy (The Legacy) | 7 | Painted animation of five defenders seen from behind on an empty stone rampart at dusk, a regular soldier, a militiaman in a straw hat, a soldier in a blue coat, an Indigenous soldier and an officer, looking out together over a calm bay towards the city. | webm 0.29 MB, mp4 0.30 MB |

The Beginning (Pasajes, Vélez-Málaga 1704) and The Challenge (later wounds, Peru, Mostaganem, arrival in 1737) have no loop: no shot shows them. The legacy loop rests on the chapter's "more" text (the collective victory, militia, pardos, Indigenous troops on the walls). Shot 41 would also fit it, but it is already the poster.

## Likeness

The legend's portrait (`portrait.jpg`, the 1853 Museo Naval copy) was cropped to the face only (`check/face.jpg`: forehead to chin, a sliver of white cravat; no coat, no scroll text), uploaded as media `dbcaaa81-6f3e-4b37-b076-3f2947797b55`, and passed as an image reference for the character sheet (`stills/charsheet.png`) and for the Lezo stills (2, 4). The sheet follows the script's Character sheet: aged about 52, wooden peg below the left knee, left eye clouded (no patch), long dark blue coat with red cuffs and gold lace, red waistcoat, white wig, tricorn. The face is an AI interpretation guided by a posthumous copy, not a likeness; the film is labelled an AI-generated dramatization at the start and on the end card.

## Credits used: 188.08 (hard ceiling for this film 210; balance 230.71 → 42.63)

Figures are from the account's transaction list (stills were billed 2 credits each, Kling std 1.5 per second).

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines | 6.8 |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 2 |
| Stills | same | 12 first takes (one, 71, not used) + 8 retakes | 40 |
| Shots | Kling 3.0 std, silent | 11 + 1 re-animation, 85 s in all | 127.5 |
| Music | ElevenLabs Music v2.5, 81 s instrumental | 1 | 11.78 |
| **Total** | | | **188.08** |

No Seedance shot (cost).

## Job ids

- Narration: vo1 `edf8f547-7060-486b-8118-17cf7993fe0c`, vo2 `c6663e62-1b53-4cb1-b5b4-9afadc58ecc0`, vo3 `70c2aba6-f0e8-4da8-acd4-2d09f3f5ae8d`, vo4 `094b031c-ab76-4ef5-b96d-bd485bd6a453`, vo5 `98370f3a-e97f-4ecf-b112-5b6833f39935`, vo6 `8056847b-a0af-4b5a-a91c-22a7933f4f33`, vo7 `50f04966-a514-4d1a-abf7-c3022e580466`.
- Character sheet: `21f246dc-3aa1-43a0-b0ba-2b08802a3528`.
- Stills used: 1 `f9b6cc76-b32d-433c-a652-eb5def787ad9` (retake), 11 `c72e2dda-e246-4099-8e05-e3a1ce1c3832` (retake), 2 `603dfa83-3261-4aa4-a72e-50ac8209c999` (second retake), 3 `b76f2a2b-68d7-47e3-96ff-c140faffdbab`, 31 `3f832a5f-2ce5-4ace-ad70-c7b5db6b66ae`, 4 `1e4cde61-67a1-4ec8-818d-ed351787a463` (retake), 41 `a445a0e7-1bf8-43af-b9b5-a911eb8612ce` (retake), 5 `e72fd216-0dbe-4ee2-9ef6-f61071d1850d` (retake), 51 `a2346091-94f6-446c-97cc-1ff21c0ff91d` (retake), 6 `8868000f-3e26-42c6-aeb4-6a3c525ad090`, 7 `126983cb-8fe6-4dfe-9036-bfe3be5130ee`.
- Stills rejected (kept as `stills/*-take1.png`, `stills/2-take2.png`): 1 `97954379-02ee-415f-b56b-c45eb1dfada8`, 11 `9c4ad470-b65a-4bac-a8be-9fb48df68d8c`, 2 `f4b89daf-ad0e-41f9-93f1-0de55a1d1db0` and `3e4c83cc-5f21-4f11-8902-c6ef8ddb6bdb`, 4 `8fc1deaa-ba66-479c-bc5f-d883e292f137`, 41 `c36b6859-bec0-4496-9c46-5359631c919b`, 5 `28698a43-afd5-434f-9af8-06edf1c48725`, 51 `72072c9e-ad00-4ed3-8798-ec1a0c7c7e1e`.
- Still made but not used: 71, an engraved city plan (`b0178dc1-1ab6-4d4d-85ad-e0b8ef3109c7`, `stills/71.png`), see below.
- Shots: 1 `eff76d81-f56d-438d-882c-d0f6b302a58f`, 11 `11b6255b-7269-4888-8de1-abc96c2658c0`, 2 `4987b40d-84d1-4d97-a1ed-3b2c95804a9e` (re-animation; first take `cbd5c313-4f32-4ede-995e-4d7b53864be5` kept as `shots/2-take1.mp4`, not used), 3 `f151365b-d001-4993-bf4a-224876d9c5da`, 31 `66be45b4-b320-4a71-891c-2946dd7c4e74`, 4 `c563ae9b-0d86-4e03-ba81-08202ea7c68d`, 41 `db9cfb57-0ba8-4e49-9eb2-86fa59485035`, 5 `7eb37f28-da50-4eda-92c5-12091b71390e`, 51 `560e9385-a01f-4759-89e4-03e8d04b171b`, 6 `13222afe-6317-4fee-a08d-945fb06daaf1`, 7 `c03097cb-2fa0-48be-83a4-f5d3bec11f4f`.
- Music: `77c91b1e-e2f3-4c6a-a6f1-ec5e4cb4ea76`.

## Shot plan

| Beat | Shots | What they show |
| ---- | ----- | -------------- |
| 1 Hook | 1, 11 | a sentry from behind on a bastion, the sea crowded with sails; the fleet itself from the shore (second angle of "sighted … well over a hundred sail") |
| 2 The defenders | 2 | Lezo on the quarterdeck at anchor, forts on the shore behind (played 1.35× slower) |
| 3 Bocachica | 3, 31 | the channel under smoke, a battered fort, sunken Spanish ships slanting out of the water, British ships beyond; defenders working a gun inside a fort (second angle of "the forts at Bocachica held") |
| 4 A shared defence | 4, 41 | Lezo and Eslava across a table with a plan, Desnaux between them, militia and Indigenous soldiers on the wall through the window; the mixed garrison on the rampart (second angle of "manned the walls") |
| 5 San Felipe | 5, 51 | ladders ending far below the parapet in grey dawn, attackers as distant silhouettes; the fortress on its hill at first light |
| 6 Withdrawal | 6 | British transports at anchor under rain, awnings, boats moving, distant ships setting sail |
| 7 Legacy | 7 | five defenders of different companies seen from behind on the empty rampart at dusk (played 1.22× slower) |

## Retakes and why

- **Still 1** (sentry and fleet): two ships flew red-and-yellow striped flags, the later Spanish colours the script forbids, and pennants. Retaken as an edit with bare mastheads and sterns.
- **Still 11** (the fleet): St George's cross and red ensigns on many ships, and letters on the nearest stern. Retaken as an edit without flags or lettering.
- **Still 2** (Lezo on the quarterdeck), two retakes: in the first take he gripped the cane with his right hand, the disabled arm, and small flags flew over the fort; the first retake removed the flags but kept the cane in the right hand and made both eyes milky. The second retake removed the cane: his right arm hangs limp at his side, his left hand rests on his sword hilt, only the left eye is clouded, the peg is on the left leg.
- **Still 4** (the council): through the window stood a medieval castle with round crenellated towers and a flag, and the table lamp was a glass-chimney oil lamp of a later century. Retaken as an edit: a low sloping coral-stone bastion with a sentry box, no flag, and a brass candlestick.
- **Still 41** (the garrison): the Indigenous soldiers wore feathered headbands and were bare-chested, one drawing a bow, which leans towards a North American stereotype. Retaken as an edit: linen shirts and straw hats, weapons at rest.
- **Still 5** (the ladders): the ladders reached nearly to the cordon, so "too short" did not read. Retaken as an edit with the ladders ending halfway up the wall.
- **Still 51** (San Felipe): a red cloth hanging on the wall read as a banner. Retaken as an edit with plain stone.
- **Shot 2**: in the first animation Lezo's mouth moves from about 1.5 s to 5 s, as if speaking (invented speech). Too little was left for a trim, so it was re-animated as a still figure with closed lips; the new take keeps his mouth closed throughout (`check/s2faces-b.jpg`; the first take in `check/s2faces.jpg`).

## Checks made

- Narration lengths checked against word counts (vo1 19 words with a spoken date in 11.1 s; vo3 30 words in 9.5 s, the fastest; vo4 30 words in 17.8 s); text word for word from the script's Voiceover column.
- Every still viewed at full frame before animation, and zoomed where flags or faces might be (3, 6, 11, 51, Lezo's face in 2), against the script's "check before animating" column and "Do not show" list: 1740s ships of the line and transports, no steam or iron; no red-and-yellow flag and no Union flag of any kind in the stills used; no legible text; no bodies, wounded men, blood or close fighting; sunken ships not exploding; the ladders visibly too short, nobody on them, attackers only as distant silhouettes; disease only implied (quiet decks under awnings, nobody close up); Lezo never alone on a wall facing the fleet; his right arm present and limp, no hook, no patch; Eslava in an army general's coat (dark grey, gold embroidery, red sash), a sober face, no gesture of insult; regulars, militia, pardo soldiers and Indigenous soldiers shown side by side with dignity in stills 31, 41, 4 (window) and 7.
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`), plus Lezo's face every 0.5 s in both takes of shot 2.
- Built film checked on `out/contact.jpg`: every shot appears once and in order (1, 11, 2, 3, 31, 4, 41, 5, 51, 6, 7), captions readable, the disclosure at the start, the end card at the end; 78.7 s. The poster frame was viewed: the garrison on the rampart, no caption. The three loops' first frames were viewed (`check/loops.jpg`).

## For the editor to look at

- **Flags.** The brief for this run said no flags unless the script specifies them, and image models draw them badly, so the British pre-1801 Union ensigns (shot list 1) and Lezo's white Spanish naval ensign (shot list 2) were left out. Stills 3, 6 and 11 keep two or three tiny colourless (in 11, one tiny red-and-white) pennants on distant mastheads.
- **The engraved plan (beat 7)**: the script's dissolve into an engraved plan of Cartagena was not used. The generated plan (`stills/71.png`) shows an imaginary star-shaped city round an enclosed harbour, nothing like Cartagena's real layout, and would mislead; beat 7 uses shot 7 alone, and the film's end card follows it.
- **Lezo's cane**: he carries no cane in the film (removed so that his disabled right arm does not grip it). His left hand rests on a sword hilt. The character sheet shows him with a cane in the wrong hand; it was used only as a face and costume reference.
- **Shot 7**: the officer's white hat plume fades out over the first seconds (small drift, kept).
- **Shot 2** is not perfectly locked-off; it pushes in slowly.
- **The fleets in stills 1 and 11** are large and uncountable, as asked; please judge whether they overstate.
- **San Felipe (still 51)**: an imagined fortress with towers and a church-like belfry, plausible in outline but not a documented view; Bocachica's fort (still 3) and the bastions in 1, 4, 41 and 7 are also imagined.
- **Uniforms**: Spanish regulars are in white coats; the pardo soldiers are given blue jackets and one defender in still 7 wears a blue coat with red facings. These are plausible, not checked against the 1741 order of battle.
- The voice and the music were not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
