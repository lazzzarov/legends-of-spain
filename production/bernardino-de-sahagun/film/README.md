# Bernardino de Sahagún film, "The Twelve Books": production log

Made 2–3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. (The run stalled once after the first narration batch; every job submitted before the stall was checked with `jobs_wait` before anything was resubmitted, and nothing was paid twice.)

## Result

| File (in `out/`, not in git)              | What                                                                       |
| ----------------------------------------- | -------------------------------------------------------------------------- |
| `bernardino-de-sahagun-film-16x9.mp4`     | 77.3 s master, 1280×720, AAC, −16.1 LUFS                                   |
| `bernardino-de-sahagun-film-9x16.mp4`     | vertical cut (centre crop)                                                 |
| `video.en.vtt`, `transcript.txt`          | captions and narration (VTT also in `public/media/bernardino-de-sahagun/`) |
| `poster.jpg`                              | beat 4 (a Nahua painter's hand colouring a small picture, shot 41); also `src/assets/legends/bernardino-de-sahagun/video-poster.jpg` |
| `contact.jpg`                             | `film.py check` sheet, one frame every 2.5 s                               |

Stills contact sheet: `stills-contact.jpg` (the 11 stills used, in film order). Per-shot frame strips: `check/frames-<shot>.jpg` (start, ¼, ½, ¾, end; made with `check/frames.sh`).

Beat starts (s): 0.0, 7.75, 23.91, 31.59, 46.61, 52.81, 62.81; end card from about 73.3. Slow-downs: beat 1 1.19×, beat 2 1.05×, beat 3 1.18×, beat 4 1.04×, beat 5 1.13×.

Rebuild: `python production/tools/film.py build bernardino-de-sahagun`, then `check` and `loops`.

## Loops for story mode (`public/media/bernardino-de-sahagun/`)

Alt text is also in `film.json`.

| Chapter   | Shot | Size (webm / mp4) | Alt text |
| --------- | ---- | ----------------- | -------- |
| beginning | 21   | 0.31 / 0.31 MB    | Painted animation of a young Franciscan friar in a grey-brown habit sitting on a bench in a sunlit adobe courtyard, taking notes as two Nahua men in white cotton cloaks speak to him. |
| challenge | 3    | 0.21 / 0.16 MB    | Painted animation of a Franciscan friar writing at a plain desk beneath a wooden crucifix, while three young Nahua men in white cloaks talk in the sunlit courtyard beyond the doorway. |
| odds      | 4    | 0.57 / 0.49 MB    | Painted animation of Nahua scholars and painters in white cotton cloaks working along a long table of loose pages, writing, grinding pigments and painting small pictures, while an old friar sits listening at the side. |
| moment    | 41   | 0.53 / 0.48 MB    | Painted animation of a Nahua painter's hand adding blue-green colour with a reed brush to a small picture of a seated man in a white cloak beside a flowering plant, on a loose sheet of paper. |

No loop for `legacy`: the only shots that show it (7, the three volumes; 71, the makers) are 6 s, shorter than the 7 s a loop needs. Shot 5 (papers scattered, 1573) would suit `odds` best but is also 6 s, so shot 4 (the makers at work, "the labour of its Nahua makers") is used.

## Credits ledger: about 166 (budget 190–210, stop line 220)

The account was shared with other films at the same time, so the balance difference means nothing. Figures are this film's own jobs at the prices the transaction log charged on 3 December: **Nano Banana Pro 2 credits per image** (not 3.5 as in the playbook), Kling 3.0 std 1.5 per second, Seed Audio 0.6–1.3 per line, ElevenLabs Music 80 s 11.63.

| Step            | Model (as run)                                       | Jobs                                    | Credits |
| --------------- | ---------------------------------------------------- | --------------------------------------- | ------- |
| Narration       | Seed Audio, preset "Arthur"                          | 7 lines + 3 retakes                     | ≈ 9 (lines not separable in the shared log; at most 13) |
| Character sheet | Nano Banana Pro requested, service ran Nano Banana 2 | 1                                       | 2       |
| Stills          | same                                                 | 11 + 4 retakes + 1 edit retake          | 32      |
| Shots           | Kling 3.0 std, silent                                | 11 shots, 74 s, no re-animation         | 111     |
| Music           | ElevenLabs Music v2.5, 80 s, instrumental            | 1 (+1 failed attempt, refunded)         | 11.6    |
| **Total**       |                                                      |                                         | **≈ 166** |

Under the budget because stills were billed at 2, not 3.5, and no shot had to be re-animated. No Seedance shot was used (nothing in this film needs fast motion).

## Job ids

- Face reference upload (crop of the Wellcome lithograph photograph, face only, no cap): media `53c92c12-14f0-4fb6-8422-be2396be3ca0`
- Character sheet (elderly friar, three views): `fdb76b6b-542a-47d5-ac8d-579f83e76e06`
- Narration: vo1 take 1 (ends abruptly, not used) `f1d37e81-fd1e-45f4-9e0e-fe8bc1bcbbbc`, **vo1 used** `57a201e3-2423-4a48-b67d-0cdf58bd8004` · **vo2** `3133e059-9867-406f-b9c3-ef7ad1d7fd51` · **vo3** `94cb36c5-c3a9-454c-8c30-0a0229d94f9a` · **vo4** `7503cfa4-5a94-4732-b448-c66d27754363` · **vo5** `ad54d51a-d7cf-4222-ad44-c465a385c402` · **vo6 used (take 1)** `a40bf595-4438-4ac3-9afd-8b0c6b466357`, take 2 `10c87910-1dda-4f73-9724-8e8cc4adf2be` and take 3 at speech_rate 10 `cccf525a-83b5-44b9-ad47-c9b98e49054b` not used · **vo7** `bf24ea1b-f2a2-43df-ba2e-223447e857c7`. Raw files in `audio/raw/`.
- Music: `acec707c-42c5-4cbb-9482-5719822cf676` (first attempt `04efab64-1bd1-46ae-a945-1aee7722547c` failed at the provider and was refunded)
- Cropped still 7 upload: media `89c386b0-4f7e-4f4f-a259-a0285104df37`

| Shot | Beat | Still used                              | Rejected still(s)                                                               | Kling shot (s)                               |
| ---- | ---- | --------------------------------------- | ------------------------------------------------------------------------------- | -------------------------------------------- |
| 1    | 1    | `5ad8dea9-d41b-4e43-bd23-0620ee5df75d`  | `abea7613-dfba-433f-8664-e69e1573d705`, `13b04681-5b7a-44da-9253-1362846e5ff4`  | `1718dc83-08d7-4e7a-abb5-c1ecc560e1ff` (7)   |
| 21   | 2    | `4290547d-e8f5-4a4b-8358-2c73e7102d38`  |                                                                                 | `5e3f61c2-04bb-48b5-80f3-a5d28443030d` (8)   |
| 2    | 2    | `b1de831f-5651-4bbe-a038-d04a887e15ea`  |                                                                                 | `e8b4156d-f00c-4722-bac9-f351af2c19ed` (8)   |
| 3    | 3    | `637be5d2-5032-46ef-a261-25c980089ac0` (titulus blanked locally) |                                                        | `4e95bf23-d24f-495a-9776-9f24b61aa328` (7)   |
| 4    | 4    | `85bff553-5022-405d-afa2-aef6c9ea59cc`  | `72bf5175-bd2e-4bcb-a696-ef8491ec12f4`                                          | `892b176a-2c4a-41e0-be2f-df5d73bf15aa` (8)   |
| 41   | 4    | `59be4dcd-3c93-465c-a303-817292fd9d3a`  | `ae66bd36-3013-4479-8f1e-4fb086ac41c4`, `bada66da-0b8b-4bdb-91ab-af9dd8906fa2`  | `15ec6d14-6a52-4d9c-b3a2-4c875d238123` (7)   |
| 5    | 5    | `13cfbc85-fe0f-4bda-9f17-d861446d500d`  |                                                                                 | `aa92dd72-a74e-43b4-9065-1dd32b069ea3` (6)   |
| 6    | 6    | `86832c3e-671a-4554-9a19-29e6f7cf32e0`  |                                                                                 | `66c4ea1d-c3f7-4494-95c5-d1bd08ce25e3` (6)   |
| 61   | 6    | `2d0c7a73-711d-4526-964a-8992fd45b046`  |                                                                                 | `7ceb6e88-0226-4627-a85a-85a0bc6887db` (5)   |
| 7    | 7    | `f32a687d-9962-4a74-927d-6c664b7c899f` (cropped, media above) |                                                           | `ca54e02e-9fbc-4622-b145-d3d7a6a7b1d7` (6)   |
| 71   | 7    | `b4b8ce66-7a0e-4892-a567-0ad687ad6647`  |                                                                                 | `784f8461-6a76-4b78-b81a-64fae11e906f` (6)   |

## Shots and where the second shots come from

Beats 2, 4, 6 and 7 run past 10 s and get two different shots; each second shot shows only what that beat's narration says:

- Beat 2: shot 21, the young friar in a courtyard taking notes while two Nahua men speak ("set out to learn Nahuatl"), then the script's shot 2 (the Tlatelolco schoolroom).
- Beat 4: the script's shot 4 (the long table: Nahua scholars and painters central, the old friar small at the left edge, listening), then shot 41, a close view of a Nahua painter's hand colouring a small picture on a loose sheet ("Nahua artists painted the pages").
- Beat 6: the script's shot 6 (the emptied workroom, one painter and one scholar still working, a quiet street through the window), then shot 61, that quiet street seen from outside: closed doors, a sleeping dog, nobody about. The epidemic is shown only through absence.
- Beat 7: the script's shot 7 (three bound volumes in a Florentine library), then shot 71, a group portrait of seven Nahua scholars and painters with their quills, brushes and loose pages ("a collective work"). This stands in for the script's "dissolve to the hands of the Nahua painters", because the painter's hands are already shot 41 and a picture is never repeated.

The order is beat 1 → 7 as scripted. No codex page is shown open: the volumes in shot 7 are closed, because the script allows only pages taken from the real manuscript images, which were not used.

## Retakes and fixes

- **Narration vo1** (take 1) and **vo6**: the waveforms end at speech level with only ~40 ms of decay, so possibly clipped. vo1 was retaken and take 2 ends in clean silence (used). vo6 was retaken twice (once at speech_rate 10); all three takes end the same way, so it is the voice's own clipped ending, not a cut. Take 1 is used. Leading silences of 0.33–0.4 s were trimmed from vo2, vo3 and vo6.
- **Still 1** (sealed letter): take 1 and take 2 both showed a modern-looking envelope with diagonal flaps. Take 3 was an edit of take 2 asking for a letter folded into a narrow packet; clean.
- **Still 4** (the makers' table): a painter was working in a bound book (the script says loose gatherings, never bound books) and the scholar's page carried large text-like script. Retaken: all sheets loose, script small and illegible.
- **Still 41** (painter's hand): take 1 had two pages of large pseudo-Latin handwriting with a few word-like groups and a wooden picture frame; take 2 was photoreal, with a modern metal-ferrule brush. Take 3 (style anchored on still 4, reed brush, blank paper round the picture) is used.
- **Still 3**: the crucifix's titulus carried pseudo-letters. Blanked locally in the still; because the shot was animated from the unedited still, the same plaque was also blanked in the video with a fixed `drawbox` (the shot is locked-off, so the patch stays in place; checked at start, middle and end). Original video kept as `shots/3-raw.mp4`.
- **Still 7**: the image came with a painted parchment border. Cropped to the inner picture (2512×1413 → 2752×1536) and uploaded before animating.
- No shot was re-animated or trimmed below its generated length.

## Checks made

- Every still viewed full frame, and zoomed where text could hide (letter, crucifix, pages in 4 and 41, book pages in 2). No legible words; remaining page marks are small illegible strokes. No flags, soldiers, candles, fire, bodies or sick people. Codex-style pictures (in 4 and 41) show only a seated figure and plants, no glyphs.
- Every shot checked at start, ¼, ½, ¾ and end (`check/frames-*.jpg`); shot 4 also checked closely at 4.5–5.8 s and shot 2's book pages at the end.
- Character: the sheet took only the face from the lithograph (no cap). Sahagún appears in a plain grey-brown habit with a white knotted cord and sandals throughout; younger with dark hair in 2, 21 and 3 (1530s–40s), white-haired and stooped in 1, 4 and 5 (1570s). The Nahua scholars and painters are the centre of 4, 6, 41 and 71; in 4 the friar sits small at the edge.
- Habit colour: undyed grey-brown wool, chosen from general knowledge of Franciscan dress of the period (not checked against a source; the blue habit of later Mexican Franciscans was avoided).
- Final film: `out/contact.jpg` viewed. Every shot appears once and in order, captions readable (beat 4's caption checked at full size), disclosure in the first seconds, end card at the end. Loudness −16.1 LUFS.
- Poster and loop thumbnails viewed.
- Narration text matches the script word for word (`film.json` checked against the Beats table). The voice and the music could not be listened to here; the music was prompted for a quiet opening, a studious middle that grows tense then sombre, and a reflective fading close, and is 80.0 s long.

## For the editor to look at

- **Poster** is shot 41 (the painter's hand), because the build takes the middle of beat 4. If you prefer the whole team at the table (shot 4), the poster beat or shot order would need changing.
- **Shot 2** ends with a strong push-in onto the students; the friar leaves the frame after about 4 s.
- **Shot 4**: as the camera pulls back, a lidded jug on a side table comes into view at the right (about 5 s on). Period-plausible, but not asked for. The windows in stills 4 and 7 have glazed casements, which may be too modern for 1570s Tlatelolco; the Florentine library in 7 is generic, not the Laurenziana's own reading room.
- **Shot 61**: a dog sleeps curled in the shade (it breathes and its ear moves in the animation). Meant as stillness; check it does not read as something worse.
- **Shot 41 / still 41**: the painted figure reclines rather than sits upright and the drawing is more European than the Florentine Codex's style.
- **Nahua dress** (white cotton cloaks knotted at the shoulder over white shirts) is interpretation, not checked against the codex's own paintings, which the character sheet asks for. In 71 the seven makers look much alike in age.
- **Still 3**: the blanked titulus is a plain plaque; a real crucifix of the time would carry INRI.
- vo6 ends abruptly in all three takes (see above).
- The script file still says "draft, awaiting the editor's approval"; it was treated as approved because the brief said so.
