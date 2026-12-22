# Hernán Cortés film, "Many Hands": production log

Made 2 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`.

## Result

| File (in `out/`, not in git)   | What                                                                             |
| ------------------------------ | -------------------------------------------------------------------------------- |
| `hernan-cortes-film-16x9.mp4`  | 81.7 s master, 1280×720, AAC, −16 LUFS                                           |
| `hernan-cortes-film-9x16.mp4`  | vertical cut for social (centre crop)                                            |
| `video.en.vtt`                 | captions (also in `public/media/hernan-cortes/`)                                 |
| `transcript.txt`               | narration text                                                                   |
| `poster.jpg`                   | poster frame from beat 6 (also `src/assets/legends/hernan-cortes/video-poster.jpg`) |
| `contact.jpg`                  | contact sheet, one frame every 2.5 s                                             |

Stills contact sheet: `stills-contact.jpg`. Per-shot frame strips: `shots/frames-<shot>.jpg` (start, ¼, ½, ¾, end; made with `shots/frames.sh`).

Rebuild: `python production/tools/film.py build hernan-cortes`, then `check` and `loops`.

Beat starts (s): 0.0, 7.7, 21.5, 27.1, 40.1, 48.1, 65.5; end card from about 77.7. Slow-downs: beat 1 1.04×, beat 2 1.15×, beat 3 1.20×, beat 5 1.07×, beat 6 1.12×, beat 7 1.07×.

## Loops for story mode (`public/media/hernan-cortes/`)

Only shots of 7 s or more can make a 7-second loop, so the 6-second shots (3, 41, 71, 7) were not candidates. No shot truly shows the Beginning or Legacy chapters, so there are three loops. The alt text is also in `film.json`.

| Chapter   | Shot | Size (webm / mp4) | Alt text |
| --------- | ---- | ----------------- | -------- |
| challenge | 21   | 0.70 / 0.57 MB    | Painted animation of a Spanish captain in a flat cap and steel breastplate at the rail of a small sailing ship, with two other ships following past a palm-lined shore. |
| odds      | 4    | 0.28 / 0.32 MB    | Painted animation of an empty temple courtyard strewn with dropped drums, feather fans and marigolds, as smoke drifts over the city and a stepped pyramid beyond. |
| moment    | 6    | 1.13 / 0.86 MB    | Painted animation of small oared sailing boats and many dugout canoes crossing a sunlit lake toward an island city of white stepped pyramids, with an army massed on a causeway. |

Shot 21 was used for The Challenge instead of shot 2 (Malintzin interpreting), because the ships in shot 2 fade away and the loop's crossfade would bring them back.

## Checks after the build

- `out/contact.jpg` viewed: every shot appears once and in order; captions are readable (beat 4's long caption fits, checked at full size); the disclosure shows for the first seconds; the end card is at the end.
- Poster (beat 6) viewed: brigantines and canoes on the lake, island city beyond, no flags.
- Loop thumbnails viewed.

## Credits ledger

The Higgsfield account was shared with other productions running at the same time, so the balance can't be used to measure this film. The ledger below counts this film's own jobs at the prices shown in the account's transaction log: still 3.5 (not the 2 in the playbook), Seed Audio 1.2 per line, Kling std 1.5 per second, music 84 s 11–12 (the log shows three ElevenLabs charges of 10.5–11.6 that minute, one of them this film's).

| Step                 | Jobs                                     | Credits    |
| -------------------- | ---------------------------------------- | ---------- |
| Narration            | 7 lines + 2 retakes of line 2            | 10.8       |
| Character sheet      | 1                                        | 3.5        |
| Stills               | 11 + 5 retakes                           | 56.0       |
| Shots (Kling 3.0 std, silent) | 11 shots, 79 s in total         | 118.5      |
| Music (ElevenLabs Music v2.5, 84 s) | 1                         | ≈ 11.5     |
| **Total**            |                                          | **≈ 200**  |

Over the 180 target, under the 220 stop. The overrun comes from the still price (3.5, not 2) and the five still retakes. To stay under 220, the last five shots were made 6–8 s rather than 9 s, and no Seedance shot was used.

## Job ids

- Face reference upload (crop of the Weiditz portrait, face only): media `928232f6-1b09-47e2-a2aa-94ee129080e4`
- Character sheet: `2da0afb4-c2f9-487c-bb6c-f9658b3860ff`
- Narration: vo1 `8328e8d1-76c5-41f0-a109-3de494ab206c`, vo2 (take 1, cut off) `e94d54ea-02e0-414b-9a9d-91561f0db118`, **vo2 (used, take 2)** `1188616a-4993-4ce1-829a-29cd43a8b52d`, vo2 (take 3, speech_rate 8, not used) `d3d428e7-bbf0-46c9-bb23-12098a43becb`, vo3 `7866b6cf-1372-4d89-9947-5532245165fb`, vo4 `c60d41a1-04c9-432d-bf87-52dd69f1bf71`, vo5 `ef4302f6-a5a5-4936-b16e-09c4142c71e8`, vo6 `6ba49e63-ccf5-4401-8dd6-ca459f274d59`, vo7 `699d4ba3-84f0-466e-b65d-092f7bdb2d6e`
- Music: `0de56ed9-be80-4a77-a2f1-50b621e97fb0`

| Shot | Beat | Still used                              | Rejected still(s)                       | Kling shot (s)                                |
| ---- | ---- | --------------------------------------- | --------------------------------------- | --------------------------------------------- |
| 1    | 1    | `ffd3f648-60fe-42d3-aa33-90fc47951650`  | `09572081-4b96-4b88-b8fd-0404b6dc626a`  | `896d8e22-54e5-4b53-a37d-6223b47bec33` (8)    |
| 21   | 2    | `1c205c3b-e271-4204-9ffe-6e3ab2eb0210`  | `416d798c-133c-4f28-9010-a569f80aba41`  | `e147df5b-e1f8-4ca2-8897-2567edb875e2` (7)    |
| 2    | 2    | `5eed0cdc-8846-44bb-a7d8-d79a8291fd23`  | `7c8b4bd0-64f4-4040-99d2-4266506f2f22`  | `84146644-d3e7-4ebd-a909-4425447cdcb5` (8)    |
| 3    | 3    | `a18e5685-3433-46c6-acc2-efff523f3716`  |                                         | `ca29edc7-a476-4e02-b9ce-de844c86f8b7` (6)    |
| 41   | 4    | `48e5fff7-a2d5-4262-ba92-f56612048835`  |                                         | `b61fee19-8ae7-4d4b-8e8d-879346c76f25` (6)    |
| 4    | 4    | `6b860fa4-2456-498f-bebb-4c080bacefff`  |                                         | `b1e72c3d-b5a9-41a1-a80a-f1b12c8dd200` (8)    |
| 5    | 5    | `5519868f-d288-41a4-874c-6dcf7cef219b`  |                                         | `3f4a2c29-7be6-4134-930c-00e53a64e454` (8)    |
| 61   | 6    | `62fa924b-7a87-4102-8373-0017c69ebc6d`  | `00352bd6-933c-4351-974e-61a7f75c1e8d`  | `5653fd58-0cc3-4f70-8965-f42628b581af` (8)    |
| 6    | 6    | `2644d397-d0a8-4ae6-b884-2356ce3563da`  | `9104e2ab-9801-4e77-b7dd-f9c2f1f732a9`  | `88a30269-62b3-496e-9ed1-12eac29225e5` (8)    |
| 71   | 7    | `c6cc4a17-5e94-4116-850f-fe96514d4b25`  |                                         | `759813f5-019c-4235-bec7-4f5723b9bf79` (6)    |
| 7    | 7    | `130a7e93-0055-472f-8e82-f9e94b73854e`  |                                         | `b10a1597-eab6-4e87-afc6-01f9338b41c7` (6)    |

Stills were requested as Nano Banana Pro; the service ran Nano Banana 2 (as in the Elcano pilot) and billed it as Nano Banana Pro.

## Shots and where the second shots come from

Beats 2, 4, 6 and 7 run past 10 s and get two different shots. Each second shot shows only what that beat's narration says:

- Beat 2: shot 21, Cortés at the rail of a caravel leaving the Cuban shore ("sailed from Cuba in February 1519"), then the script's shot 2 (Malintzin interpreting on the coast).
- Beat 4: shot 41, the empty plaza at Cholula below its temple platform, with dropped baskets and spilled maize, aftermath only, no people ("At Cholula …"), then the script's shot 4 (the empty courtyard after Toxcatl).
- Beat 6: shot 61, the allied army of several peoples at rest on a lakeshore ("Tlaxcalans, Texcocans and others"), then the script's shot 6 (brigantines and canoes).
- Beat 7: shot 71, a formal group portrait of Malintzin among Tlaxcalan and Texcocan lords, with Cortés smaller at the edge ("not one man's achievement … coalition … Malintzin"), then the script's shot 7 (Nahua painters at work on a manuscript page).

Smallpox, the fall of the city and the killings are not shown, as the script's "Do not show" list requires.

## Retakes and why

- Narration line 2, take 1: stopped at 17.78 s with no trailing silence and still loud at the very end, so it was very probably cut off. Take 2 (default speed, 13.9 s, ends in silence) is used. Take 3 at speech_rate 8 was made as a fallback and not used.
- Still 1: the town was European (tiled roofs, wooden doors, a bell tower). Retake: a flat-roofed adobe town with a stepped temple platform.
- Still 21: a pennant at the masthead of a following ship. Retake: bare mastheads.
- Still 2: red pennants on the anchored ships (the script says no flags for this shot). Retake: same composition with bare mastheads.
- Still 61: the warriors' tunics carried letter-like marks (C, E, X); the causeway had Roman arches; a foreground figure held steel swords. Retake: plain cloth and feathers, a straight earthen causeway.
- Still 6: a pennant on a brigantine, a banner in a canoe and a standard on the causeway. Retake: same composition, no flags.
- No Kling shot was re-animated. Two were trimmed: shot 3 to 5.2 s (the captain disappears from the doorway at about 5.5 s), shot 2 to 5.5 s (the anchored ships slowly fade from the bay after about 4 s).

## Checks made

- Every still viewed at full frame, with close-ups of masts, sails and clothing bands, against the script's "check before animating" column and "Do not show" list.
- Every shot checked at five points (start, ¼, ½, ¾, end); shots 3 and 61 also checked closely around the suspect moments.
- Armour: the character sheet and every Cortés still show a plain breastplate, a flat cap, no plumes and no full plate; the other Spaniards wear rounded open helmets without combs.
- Brigantines are drawn as small open oared lake boats with one square sail, not ocean ships. The ships at sea in beats 1–2 are caravels or small carracks.
- Disclosure: on screen for the first 3.5 s (build) and on the end card.
- Narration: matches the script word for word (film.json `narration`, checked against the Beats table).
- Music: checked by length (84.0 s) and loudness (about −18 dB through the middle, about −34 dB over the last seconds). It could not be listened to here.

## For the editor to look at

- Malintzin's, the Tlaxcalan lords' and the Maya lord's dress is interpretation guided by the prompts (white cotton mantles, twisted red-and-white Tlaxcalan headbands with white feathers, a huipil). It was not checked against a specific source image, which the script's character sheet asks for. Texcocan and Otomí dress in shot 61 is generic.
- Still 3 (Tlaxcalan council) has a European-looking studded wooden door; still 71 is set in a European-style stone hall with a glazed window. Both read as interpretive, but a historian might object.
- Still 41: Cholula's temple is drawn as a generic twin-shrine pyramid, not Cholula's own great platform.
- Still 1: a sliver of tiled roof remains at the far left edge in the first seconds.
- Shot 61: one allied warrior near the centre seems to hold a straight blade. The script bans steel only on the Mexica side, but it may still be worth a look.
- Shot 6: a small feather device on a pole at the far left of the causeway may read as a standard.
- Narration line 2 has long pauses around the dates (the voice's own pacing).
- The voice and the music were chosen without listening.
- The script file still says "draft, awaiting the editor's approval"; it was treated as approved because the brief said so.
