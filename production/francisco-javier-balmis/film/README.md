# Francisco Javier Balmis film — production log

"Arm to Arm". Made 22 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The cut is in `film.json`; rebuild with `python production/tools/film.py build francisco-javier-balmis`.

## Result

| File (in `out/`, not in git)               | What |
| ------------------------------------------ | ---- |
| `francisco-javier-balmis-film-16x9.mp4`    | 78.9 s master, 1280×720, AAC |
| `francisco-javier-balmis-film-9x16.mp4`    | vertical cut for social (centre crop) |
| `video.en.vtt`                             | captions (also in `public/media/francisco-javier-balmis/`) |
| `transcript.txt`                           | narration text |
| `poster.jpg`                               | poster frame, beat 3: its frame falls on shot 31, Isabel Zendal on deck with the boys as A Coruña recedes, no caption on it (also `src/assets/legends/francisco-javier-balmis/video-poster.jpg`) |
| `contact.jpg`                              | contact sheet, one frame every 2.5 s |

`stills-contact.jpg` (in this folder) shows the twelve stills used and the character sheet.

Story-mode loops (`public/media/francisco-javier-balmis/loop-<chapter>.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter | Shot | Alt text | Size |
| ------- | ---- | -------- | ---- |
| challenge (The Challenge) | 1 | Painted animation of an open wooden chest lined with straw holding small sealed glass plates and wax-stoppered glass vials beside a candle, with an old world map marked with dotted sea routes on the wall behind. | webm 0.16 MB, mp4 0.21 MB |
| odds (Against the Odds) | 3 | Painted animation of a line of small boys in grey coats and caps walking up a gangway onto a three-masted ship at a stone quay on a grey morning, while a woman in a white cap and brown shawl holds the youngest boy by the hand. | webm 0.62 MB, mp4 0.55 MB |
| moment (The Defining Moment) | 5 | Painted animation of a lone sailing ship on a wide sunlit ocean above an engraving-style cutaway of its cramped hold, where small boys rest on blankets among barrels, sacks and coils of rope. | webm 0.38 MB, mp4 0.35 MB |

The Beginning (Alicante, training, Caribbean, the 1803 translation) has no loop: no shot shows it. The Legacy has no loop: the shots that fit it (6, the poorhouse; 7, the vaccination hall; 61, the letter) are 6 s, shorter than the 7 s source a loop needs.

## Likeness

The legend's portrait (`portrait.jpg`, an engraving of about 1800, provenance unverified) was cropped to the head only (`check/face.jpg`: wig curls, face, top of the neckcloth; no coat, no engraver's mark), uploaded as media `dedb143f-f733-4e32-95be-1862e6d14714`, and passed as an image reference for the character sheet (`stills/charsheet.png`) and for the Balmis stills 2, 61 and 71. The sheet follows the script's Character sheet: lean, clean-shaven, greying hair tied back, dark tailcoat, buff waistcoat, white neckcloth, breeches and stockings, cloak; no white coat. The generated face is thinner than the engraving's. It is an AI interpretation, not a likeness. Isabel Zendal has no known portrait: the sheet gives her a generic face (white linen cap, brown shawl, dark dress, apron), used for stills 3, 31, 4 and 71. José Salvany (41, far away and turned from the camera; 71, the younger dark-haired man) also has a generic face. The film is labelled an AI-generated dramatization at the start and on the end card.

## Credits used: about 183 (hard ceiling for this film 210)

The Higgsfield account was shared with another film run at the same time, so the figures are my own per-job ledger checked against the prices in the transaction list (stills billed 2 credits each; Kling std 1.5 per second; my music job 11.92). Balance at start 512.13.

| Step | Model | Jobs | Credits |
| ---- | ----- | ---- | ------- |
| Narration | Seed Audio, preset "Arthur" | 7 lines | ≈ 6.5 (0.6–1.2 a line; my lines are interleaved with the other film's in the list) |
| Character sheet | Nano Banana Pro requested; the service ran Nano Banana 2 | 1 | 2 |
| Stills | same | 12 first takes (one blocked by the safety filter and refunded) + 8 retakes/re-generations | 38 |
| Shots | Kling 3.0 std, silent | 12, 83 s in all, no re-animation | 124.5 |
| Music | ElevenLabs Music v2.5, 82 s instrumental | 1 | 11.92 |
| **Total** | | | **≈ 183** |

No Seedance shot (cost). Note: the account auto-topped-up 363 credits at 19:32 UTC while both films were running (and once more at 19:22, before this run began).

## Job ids

- Narration: vo1 `0fa98d92-a782-4fe4-9a97-e8078be1bb2e`, vo2 `253c6a1e-9097-43f4-a77a-d5c1b811d87c`, vo3 `10383443-1eff-4ef3-b2f0-0036e484e211`, vo4 `96db4fd6-cce1-4f09-8fbb-3c0f03df5d72`, vo5 `70b442d2-46cf-401d-b25e-79219939e097`, vo6 `d4af4418-b5bd-4ee1-ad6d-7cf953b03eac`, vo7 `3394b9f9-4a81-4914-8651-e7d2bf16b9a4`.
- Character sheet: `01afd139-9957-4adb-b8b7-53d3c2495bfc`.
- Stills used: 1 `31b9f2d6-dc20-4caa-ab2a-9f4739c251d5` (retake), 2 `15d6b371-9e3f-4957-9311-a44cfac17dfd`, 21 `0658f93a-d296-43c8-9fb0-4d8b8e46d18e` (second retake), 3 `d07b47a2-03f8-4a9a-add8-a56e7cab0b23`, 31 `7819ffe5-07c0-45bf-a0d9-7567671dcde9`, 4 `610e547f-0279-43d4-9dbe-13e165cf181c` (retake), 41 `be281796-de38-4fc8-a9fe-b9ac14db0ad3`, 5 `fd9c169f-e03b-4501-9613-7e3e59132a8e` (edit of a re-generation), 6 `ec0ca393-7723-4756-8c8e-0f8ce8471a46`, 61 `85eb7c14-f879-425f-8493-39b0e1b543e4` (retake), 7 `09124121-1f13-4f10-968f-4a66c42071b3` (retake), 71 `35981005-ab16-47ec-9b12-4ed75e286797`.
- Stills rejected (kept as `stills/*-take1.png`, `stills/21-take2.png`): 1 `44935d9a-67e6-4442-b7f2-6c30ebe83901`, 21 `6209681b-c15c-4a43-8cd2-983f370fa19e` and `0b0a9321-8412-48b2-8558-3dfa628ed20d`, 4 `1fc8f042-f1f7-4040-ade7-dfe0967fda5a`, 5 `14a24bde-edce-4d5c-aa09-95e23507d51e`, 61 `ca2d6651-371e-444c-bcda-2132ede1f464`, 7 `6a0dfc23-24e5-4abe-b8c2-dba20dfa7664`. Blocked, no image, refunded: 5 `84151631-0e3f-42f7-aacc-f19ab1e8d3ae`.
- Shots: 1 `c2fdf9bc-460d-4388-8d3a-f0ff601b0704`, 2 `ac21812f-505f-4fc2-a9f1-0467a12b7893`, 21 `f1d4f8ea-daed-449f-9455-529f328973e0`, 3 `f2a3afd0-0bb0-4936-b7ed-9150dc02b2df`, 31 `8ccfefa7-0c59-4add-9c4f-dab9dfa4fbf0`, 4 `1bc46a9a-427d-4733-babb-42cba2bdcb47`, 41 `9fd13074-4cd0-4b1d-8886-a34d6fab5cfd`, 5 `729877e3-d42e-4745-b0a6-1af63860bbf4`, 6 `6e424fea-e5bf-4047-80c6-aac2dc4c98ba`, 61 `ac9fe246-6ff4-480c-858d-279e97e2ca7f`, 7 `bbbb00b8-393a-4076-b190-c77badf82f88`, 71 `cdb39de4-efcb-4d1e-9327-3f1086191db8`. Three Kling submissions (3, 31, 41) were first refused with "Out of credits" while the balance showed 347; nothing was created or charged, and they were resubmitted once.
- Music: `c11157cb-842b-451a-b45a-cc3b844cac1b`.

## Shot plan

| Beat | Shots | What they show |
| ---- | ----- | -------------- |
| 1 Hook | 1 | an open ship's chest with sealed glass plates and wax-stoppered vials by a candle, an old world map with dotted routes behind |
| 2 The plan | 2, 21 | Balmis at his desk with a written plan, a sea chart and a lancet in its case; two small boys on a bench with sleeves rolled up, faces turned away (the script's "two children's bare forearms" inset, as its own shot) |
| 3 A Coruña | 3, 31 | boys in grey coats climbing the gangway of a three-masted ship at a granite quay with glazed galleries, Zendal holding the youngest by the hand; Zendal on deck with the boys around her as the harbour recedes (second angle of "Isabel Zendal cared for them") |
| 4 Caracas | 4, 41 | one boy on deck with a sleeve rolled up, Zendal's hand on his shoulder, a green tropical coast behind; a small party on horses and mules leaving a valley town towards the mountains, the young leader (Salvany) far off, others watching |
| 5 The Pacific | 5 | a lone ship under a hard sun above an engraving-style cutaway of a cramped hold where boys rest on blankets |
| 6 The price | 6, 61 | five boys in a poorhouse courtyard holding funeral candles before a closed door; an older Balmis writing a letter by candlelight (second angle of "Balmis protested") |
| 7 Legacy | 7, 71 | local practitioners (mestizo and Indigenous) tending children's arms in a whitewashed hall beside an open register, mothers of mixed origin on the benches; Zendal, the boys, Balmis and Salvany together at the rail of the ship |

## Retakes and why

- **Still 1** (the chest): the lamp was a glass-chimney oil lamp of a later century and the picture looked photographic. Retaken as an edit: a brass candlestick, painted texture. The candlestick still has a small burner-like collar under the candle.
- **Still 21** (children's arms), two retakes: the first take showed one person's arms with adult hands; the first retake two figures but with teenage-to-adult hands and arms. The second retake shows two small boys from the side, faces turned away, sleeves rolled, feet dangling: clearly young children. It shows the rolled sleeves rather than bare forearms in close-up.
- **Still 4** (boy on deck): a square white pad on his upper arm read as a modern adhesive dressing. Retaken as an edit: sleeve rolled, arm bare and unmarked.
- **Still 5** (the Pacific): the first prompt (children lying asleep on a dirty hold floor) was blocked by the service's safety filter and refunded. The reworded take had a pennant on the masthead and letter-like marks along the hull; retaken as an edit with bare mastheads and a plain hull.
- **Still 61** (Balmis writing): asked to replace a diamond-flap envelope (a later shape) with a folded letter packet; the edit kept the envelope (now with a red seal). Not retaken again; see below.
- **Still 7** (vaccination hall): the practitioners and families all looked European, against the script's "local doctors of the place, not only Europeans". Retaken as an edit: a mestizo physician and an Indigenous practitioner, families of Indigenous, mestizo, African and creole origin, some women in rebozos.
- No shot was re-animated.

## Checks made

- Narration lengths against word counts (vo1 16 words in 6.4 s; vo3 26 words in 13.6 s; vo4 30 words in 13.8 s; vo7 18 words in 10.1 s); text word for word from the script's Voiceover column.
- Every still viewed at full frame before animation, and zoomed where text, flags or dressings might be (2's sea chart, 31's distant harbour, 4's arm, 5's hull), against the script's "check before animating" column and "Do not show" list: no syringes, needles, lancet on skin, cuts, pustules or sores; no sick, crying or dying child; no child smiling or saluting; the boys small (three to nine) in 3, 31, 6 and 71; Zendal clearly in frame in 3, 31, 4 and 71; one child in focus in 4; the hold in 5 cramped and untidy, nobody in close-up; no officials and no Balmis in 6; Balmis never alone on a prow (he shares 71 with Zendal, Salvany and the children); no white coats, masks, steamships or flags in the stills used. The enslaved women bought in Havana are not shown, as the script does not narrate them.
- Every shot checked at start, middle and end frames (`shots/frames-*.jpg`).
- Built film checked on `out/contact.jpg`: every shot once and in order (1, 2, 21, 3, 31, 4, 41, 5, 6, 61, 7, 71), captions readable, the disclosure at the start, the end card at the end; 78.9 s. The poster frame was viewed: Zendal and the boys on deck, no caption. The three loops' first frames viewed (`check/loops.jpg`).

## For the editor to look at

- **Still 61's envelope**: a diamond-flap envelope with a red wax seal lies on Balmis's table; envelopes like this were uncommon before the 1840s (a folded letter would be likelier in 1810). One edit failed to remove it.
- **Still 2's chart** carries a few tiny letter-like marks (no real words); the papers have illegible scribble.
- **Still 3's caps**: the boys wear flat cloth caps that look a little later than 1803.
- **The world map (still 1)** is a generic, fairly modern-looking world map with dotted routes; it does not trace the expedition's real routes. The script's closing world map with Balmis's and Salvany's routes was **not made**: as with the Lezo film's city plan, a generated map would draw routes and coasts wrongly. Beat 7 closes instead on 71 (all of them together on deck), which illustrates "the expedition belonged to many".
- **Salvany appears twice** (41, far away; 71, in the group), though the character sheet says "shown once". In 71 he is one of a group, not singled out. 71 is a composed picture of people who did sail together from A Coruña, not a documented moment.
- **Shot 41**: the riders move along the road that runs past the town, so "leaving southwards" reads only loosely; the watchers include children (the expedition did travel with children).
- **Shot 5** pushes in strongly towards the boys in the hold; the last seconds show them at medium distance, resting, no distress.
- **Shot 2**: near the end Balmis lays a sheet over the chart (a page turn, no new object).
- **Shot 3**: Zendal lets go of the youngest boy and walks with the line towards the gangway in the second half.
- **Still 7**: the nearest children are babies on their mothers' laps, bare-chested; the practitioner's hand is at the child's upper arm, nothing visible.
- Zendal's apparent age (about 35) and all faces are interpretation.
- The voice and the music were not listened to (no audio playback here).
- Not done: YouTube upload (editor), `video.transcript` and `video.*` in the legend file (read-only for this run).
