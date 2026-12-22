# Francisco de Orellana film — production log

"The River Will Not Let Us Go". Made 2–3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The run stalled once, after the narration and character sheet were finished and before any still was submitted; nothing was submitted twice.

## Result

| File (in `out/`, not in git)              | What                                                                                    |
| ----------------------------------------- | --------------------------------------------------------------------------------------- |
| `francisco-de-orellana-film-16x9.mp4`     | 69.3 s master, 1280×720, AAC, −16.3 LUFS                                                |
| `francisco-de-orellana-film-9x16.mp4`     | vertical cut (centre crop)                                                              |
| `video.en.vtt`, `transcript.txt`          | captions and narration text (VTT also in `public/media/francisco-de-orellana/`)         |
| `poster.jpg`                              | beat 6 (two patched brigantines leaving the mangrove shore, the friar writing at the stern); also `src/assets/legends/francisco-de-orellana/video-poster.jpg` |
| `contact.jpg`                             | `film.py check` sheet, one frame every 2.5 s                                            |
| `stills-contact.jpg`                      | the 10 stills used                                                                      |

Site loops (`public/media/francisco-de-orellana/loop-*.{webm,mp4,jpg}`), alt text in `film.json`:

| Chapter   | Shot | Shows                                                                 | Size (webm / mp4) |
| --------- | ---- | --------------------------------------------------------------------- | ----------------- |
| challenge | 1    | the starving camp on the Coca with the half-built boat                | 0.50 / 0.46 MB    |
| odds      | 31   | men boiling leather in a pot in the boat                              | 0.63 / 0.54 MB    |
| moment    | 4    | forging nails beside the second boat in Aparia's lands                | 0.62 / 0.53 MB    |

`beginning` and `legacy` have no loop: no shot shows Trujillo, Peru or Guayaquil, and the only legacy-like shot (7, the chart) is 6 s, too short for the 7-second loop source.

Rebuild: `python production/tools/film.py build francisco-de-orellana` (then `check`, `loops`).

## Credits used: about 160–182 (budget about 190–210, stop line 220)

Other films used the account at the same time, so the balance means nothing; these are this film's own jobs. Still prices are uncertain: the playbook says 3.5 per still, but the shared transaction log for 3 December shows Nano Banana Pro images charged 2 each. Kling and music figures are confirmed in the log.

| Step            | Model (as run)                                        | Jobs                         | Credits                      |
| --------------- | ----------------------------------------------------- | ---------------------------- | ---------------------------- |
| Narration       | Seed Audio, preset "Arthur"                           | 7 lines                      | ≈ 6.5 (not separable in the shared log) |
| Character sheet | Nano Banana Pro requested, service ran Nano Banana 2  | 1                            | 2–3.5                        |
| Stills          | same                                                  | 10 + 3 retakes               | 26–45.5                      |
| Shots           | Kling 3.0 std, silent                                 | 10 shots, 77 s, no re-animation | 115.5                     |
| Music           | ElevenLabs Music v2.5, 71 s instrumental              | 1                            | 10.32                        |
| **Total**       |                                                       |                              | **≈ 160–182**                |

No Seedance shot was used.

## Job ids

- Portrait upload (face reference for the sheet only): media `2e5bf5bd-affc-4189-af87-a790d41b9a80`
- Narration vo1–vo7: `512aedc0-3775-4293-bbdf-f3264505787f`, `7efaf50f-1edf-48d1-9a8f-e1dabe3635b8`, `64c97ea4-43e3-4009-a2fd-9144c9e1872c`, `a72ee8bc-8f35-42f4-afb8-38e469d3ca36`, `c9609bf8-0e9b-400e-9899-1c9d833770ea`, `8f331c5f-5b71-49be-8979-8d32df12eb54`, `b00a2407-2408-4e4c-be38-8abb6d2b4563`
- Character sheet: `4113d006-acb9-4518-bd81-cd2d3d8b0546` (mirrored locally, uploaded as media `028f1155-0272-4b31-b607-0c32ab4a2a7e`, used as reference)
- Stills used: 1 `0ac49997-f28e-4515-8101-35fa068f6873` · 2 `bd9eee52-2a71-4232-b111-9701111a7e6b` (mirrored, uploaded as media `6eae9cea-2915-437e-897d-815443de8232`) · 21 `6f47bad9-bb31-4d6c-a8bb-1949fbc7bed1` · 3 `adefe888-13c7-4d0d-8d5e-29bb373e553c` · 31 `a7f37771-2d65-4732-b151-0bfd918a58e6` · 4 `77551ab8-5b45-4000-91cc-bb54d231c6a8` · 5 `7f9b34dc-a9a9-4c98-a84e-1210645fc9b1` · 6 `c3ae51b6-87d6-40f1-ba48-84fc07833e4b` · 7 `1d6afe37-a509-4c9e-b4d6-5fe101b4995d` · 71 `5ccf89e0-80ac-4c19-9ee9-5406769fb02d`
- Rejected stills: 6 `22ff0675-fa5a-44de-adc4-dc85654c5bf9` (`stills/6-take1.png`), 6 `0d819e4d-2661-4074-9db5-65de7141ff0a` (`6-take2.png`), 7 `95c03a3a-fedb-40a7-b804-dd3f5381f632` (`7-take1.png`)
- Shots: 1 `f19494b2-fc2a-4951-8ea5-0615a24758f1` · 2 `14d1f50f-3675-4333-85b6-acf6bb4cd735` · 21 `6667c632-90a6-4674-8b89-f5b02f1faf8c` · 3 `56e0e34c-2d9c-44ae-b1e5-52add2955e1d` · 31 `96b30921-2b34-4a69-ad55-ee3e88a8358f` · 4 `0e224533-eb49-4f69-baa0-6673d00f2a2a` · 5 `a243168a-6747-44a4-88c0-895c8f8495e9` · 6 `0ab37d2c-fed6-4abf-8c26-a8ec79135c19` · 7 `cfc8e342-8da3-4d26-909f-0d66a471f60e` · 71 `5211919d-2af2-4ee2-b140-be64f99309ec`
- Music: `a012b256-1f06-4f6a-84dc-02f422e7ac2e`

## The cut

| Beat | Shots (usable s, zoom) | Notes |
| ---- | ---------------------- | ----- |
| 1 | 1 (9) | rainy camp: Spaniards, Andean porters, African men, half-built boat on trestles |
| 2 | 2 (8) + 21 (7) | boats push off, men on the shore watch without gestures; then the Dominican friar standing among the rowers (the narration's "their friar counted"), Orellana at the steering oar behind |
| 3 | 3 (6) + 31 (6) | aerial: tiny boat and canoes on the brown river, pot smoking, no settlements; then men boiling belts and a shoe sole |
| 4 | 4 (9.5) | forge, nails, ribs of the second boat, villagers watching beside thatched houses |
| 5 | 5 (10) | populated bluff, canoe offering baskets of food to the Spaniards' boat, warriors with shields standing on the bank; no fighting |
| 6 | 6 (9) | two patched brigantines leave the mangrove shore; friar with a linen pad over one eye writing |
| 7 | 71 (6, 1.15) + 7 (6, 1.05) | a busy Amazonian riverside town at daily work; then a 1540s-style chart with villages along the whole river, no lettering |

No picture is used twice. Captions are the script's on-screen text; beat 1 and the last beat carry none.

## Character decisions

- **Orellana's lost eye:** the YAML says only that he lost an eye. The script asked to settle which one; I chose the **left**, matching the eye patch on the Trujillo bust (the legend's portrait), and show a plain dark cloth patch (interpretation). The sheet came out with the patch on the right eye, so the sheet was mirrored before use; still 2 also came out on the right and was mirrored (a river scene with no text, so mirroring changes nothing else). In 21 the patch is on his left as generated.
- **Face:** taken from the bust's structure only (no helmet). He reads older than thirty; thin and sunburnt as the script asks.
- **Carvajal:** Dominican habit (white habit, black cloak, tonsure). Both eyes uninjured in beat 2 (before the arrow); a clean linen pad over one eye in beat 6 only, no wound.

## Retakes and fixes

- **Character sheet:** patch on the wrong (right) eye in all three views. Fixed by mirroring, no retake.
- **Still 2:** patch on the right eye. Fixed by mirroring, no retake.
- **Still 6, retake 1:** the first take's friar wore a bandage across his forehead with both eyes visible, not a bandaged eye. Retaken; the retake's bandage covered both eyes and read as a blindfold.
- **Still 6, retake 2:** the same image edited so that only one eye is covered by a linen pad on a strip and the other eye is open. Accepted.
- **Still 7:** the first chart looked like a modern fantasy map with European cottages and chimneys standing in for Amazonian villages. Retaken as an ink-and-wash chart with rhumb lines and round and oval thatched houses; no lettering.
- **Shot 71:** a faint vertical pale streak (like a paper crease) appears near the right edge from about 1.5 s. Cropped out with a 1.15 zoom.
- **Shot 7:** a white margin around the chart sheet; reduced with a 1.05 zoom.
- **Narration:** vo2 had a click and 2.3 s of leading silence (trimmed 2.5 s); vo3 and vo6 leading silence trimmed; vo5 1.5 s trailing silence trimmed. Raw downloads in `audio/raw/`.
- No shot needed re-animating.

## Checks made

- Every still viewed full size; eye patches and the friar's dressing checked zoomed (`check/z*.jpg`). No legible text, no flags or crosses on poles, no plate armour or morions, no galleons, no blood or bodies. The brigantines are small open oared boats with one mast.
- Script checks: porters and African men present in 1 and in the crew (2, 21, 31); no tents in rows; no gestures of betrayal or promise in 2; no food other than leather in 3/31 and no settlements in 3; simple forge only in 4, no Aztec or Inca imagery; gifts and armed men both visible in 5, with no wounds, bodies or burning houses; two boats, few men, no port in 6; chart without labels or modern coastlines in 7. No women warriors anywhere. No flag- or cross-planting.
- Amazonian people shown in plain cotton cloth and light body paint, in large thatched communal houses; dignified daily life in 71.
- Every shot checked at five points (`shots/frames-*.jpg`); the friar's dressing checked zoomed at start, middle and end of shot 6.
- Final film: `film.py check` contact sheet viewed; each shot appears once and in order, captions readable (checked full size at 42 s), disclosure at the start, end card at the end. Loudness −16.3 LUFS.
- Narration lengths plausible after trimming (about 2–2.8 words a second; vo2 and vo4 are slow, with long pauses around the dates and names). The voice and the music were not listened to (no audio playback here).

## For the editor to look at

- **Which eye:** the left was chosen to match the bust; the sources do not say. Mirrored images (sheet and still 2) are a deliberate fix.
- The reference sheet was not passed to stills 5, 71 and 7 (Indigenous scenes and the chart) so that Spanish clothing or an eye patch would not leak into those figures. The playbook says to pass it as a style reference everywhere; this is a deviation.
- Amazonian dress, body paint, shields and house forms are general interpretation, not checked against a source. Still 7's beehive houses are a chart convention, not a claim about building types.
- Still 4: the anvil has a modern-looking horn, and the "ribs of a second, larger boat" read as a smaller finished hull with ribs. The forge flame flares at the end of shot 4 (inside the used 9.5 s).
- Still 5: the Spaniards' boat is a small rowing boat rather than the brigantine. Smoke plumes are from cooking fires on the bluff, but at a glance a viewer might read them as something burning.
- Still 71 has dark smoke plumes behind the town (cooking fires intended).
- Shot 6 pulls back rather than the planned push-in; shot 1 barely moves.
- The canoes in 2 and 21 look more like small plank boats than dugouts.
- The description in `youtube.md` adds no facts beyond the YAML; please check it.
- Credits: about 160–182, depending on the still price (see the ledger).
