# Miguel López de Legazpi film, "The Sealed Orders": production log

Made 2–3 December 2026 from the approved script (`../video-script.md`), following `production/FILM_PIPELINE.md`. The script file still says "draft, awaiting the editor's approval"; it was treated as approved because the brief said so.

## Result

| File (in `out/`, not in git)              | What                                                                                     |
| ----------------------------------------- | ---------------------------------------------------------------------------------------- |
| `miguel-lopez-de-legazpi-film-16x9.mp4`   | 74.6 s master, 1280×720 H.264, AAC, −16.2 LUFS                                           |
| `miguel-lopez-de-legazpi-film-9x16.mp4`   | vertical cut (centre crop)                                                               |
| `video.en.vtt`, `transcript.txt`          | captions and narration text (VTT also in `public/media/miguel-lopez-de-legazpi/`)        |
| `poster.jpg`                              | beat 4, shot 4: Legazpi on the shore by the new palisade watching the San Pedro leave; also `src/assets/legends/miguel-lopez-de-legazpi/video-poster.jpg` |
| `contact.jpg`                             | `film.py check` sheet, one frame every 2.5 s                                              |

Stills contact sheet: `stills-contact.jpg` (the 11 stills used, in film order). Per-shot frame strips: `shots/frames-<shot>.jpg` (start, ¼, ½, ¾, end; made with `check/frames.sh`).

Beat starts (s): 0.0, 9.1, 14.0, 25.2, 36.4, 45.4, 60.3; end card from about 70.6.

Rebuild: `python production/tools/film.py build miguel-lopez-de-legazpi`, then `check` and `loops`.

## Loops for story mode (`public/media/miguel-lopez-de-legazpi/`)

Only shots of 7 s or more can make a loop (1, 4, 5, 61, 6). Two chapters are truly shown by one of them; alt text is also in `film.json`.

| Chapter | Shot | Size (webm / mp4) | Alt text |
| ------- | ---- | ----------------- | -------- |
| moment  | 5    | 0.53 / 0.49 MB    | Painted animation of a lone weathered galleon plunging through a cold grey sea under full sails, spray bursting at the bow, a friar in a black habit standing at the rail among a few thin sailors. |
| legacy  | 6    | 0.42 / 0.40 MB    | Painted animation of three Tagalog rulers in long embroidered robes and headcloths standing face to face with a grey-bearded Spanish official and his companions, two interpreters speaking between them, before a wooden palisade and stilt houses on a river. |

No loop for `beginning` (Zumarraga, Mexico City: not shown), `challenge` (the four ships are in shot 2, only 6 s long; shot 1 shows the opening of the orders, which is in the hook, not this chapter) or `odds` (Cebu is in shots 31 and 3, both 6 s). Legacy's loop shows the negotiation through two interpreters, which is in that chapter's "more" text.

## Credits ledger: about 212 (budget about 190–210, stop line 220)

The Higgsfield account was shared with other films at the same time, so the balance can't measure this film. Figures are this film's own jobs at the playbook prices (still 3.5, Kling std 1.5/s, Seed Audio up to 1.2 a line, music about 9.5 per 65 s).

| Step            | Model (as run)                                       | Jobs                                   | Credits |
| --------------- | ---------------------------------------------------- | -------------------------------------- | ------- |
| Narration       | Seed Audio, preset "Arthur"                          | 7 lines + 1 retake (vo3)               | ≈ 9.6 (at most 1.2 each) |
| Character sheet | Nano Banana Pro requested, service ran Nano Banana 2 | 1                                      | 3.5     |
| Stills          | same                                                 | 11 + 4 retakes                         | 52.5    |
| Shots           | Kling 3.0 std, silent                                | 11 shots (78 s) + 2 re-animations (12 s) | 135.0 |
| Music           | ElevenLabs Music v2.5, 77 s instrumental             | 1                                      | ≈ 11.3  |
| **Total**       |                                                      |                                        | **≈ 211.9** |

About 2 over the 210 target. 9 of that is my own mistake: shot 3 was first animated from the rejected still (see below) and had to be redone. No Seedance shot was used.

## Job ids

- Face reference (crop of the 1887 engraving, face only, no helmet): media `91639bc3-56eb-42fc-8993-4399b490024c`
- Character sheet: `de4d0ea3-5612-44f0-8855-206aa7864c00`
- Narration: vo1 `da8fd35a-9438-401e-aa2e-e29b60d3e290`, vo2 `18487167-55b4-471f-a560-3e55293f4097`, vo3 take 1 (cut off, not used) `d50060e1-992e-4440-95d5-c1272a657f2c`, **vo3 take 2 (used)** `b0e74b04-1e66-44ca-a9f6-a46bb39eae1c`, vo4 `b794af1f-89a6-4cb7-a42b-72b8a60963b8`, vo5 `a584f667-7411-4d82-89c0-a16566cbb021`, vo6 `634ed7a4-22fd-4181-ac30-f851ff82beea`, vo7 `75b9e562-d70d-4b9c-8a05-777008013960`
- Music: `f08cb69b-4e2a-4228-9881-421e7ddb94bd`

| Shot | Beat | Still used (fix)                                        | Rejected still                          | Kling shot used (s)                         |
| ---- | ---- | ------------------------------------------------------- | --------------------------------------- | ------------------------------------------- |
| 1    | 1    | `193b1c41-78f4-42e0-a778-cf496596a486` (blurred pseudo-letters; upload `3948d84d-62f2-4941-8143-677a8077d60f`) |  | `b070abf3-ccfa-421e-a38e-c35c0183f20e` (9) |
| 2    | 2    | `7aecfa36-672e-462b-a585-92c3bcdaa3ef` (cropped paper border; upload `b668d530-3872-4c46-a87d-e232bda9a1a1`) |  | `b7e9c6d3-d546-421b-8dc2-f054336f65a9` (6) |
| 31   | 3    | `6f122e3f-710c-49cf-b339-4ea77252a636`                  |                                         | `c7db2f8d-b168-4e25-87c6-be9d4ca23fc1` (6); rejected `3f5e379d-c4fe-4ad0-8783-7c8146529cf2` |
| 3    | 3    | `3a8e8762-5c80-4597-8dda-04b69175db10`                  | `c74986dd-5f67-4950-9e7d-eca0ecde5b68`  | `6f54d011-d905-431e-9842-27b778fcbd06` (6); rejected `877611ab-6fc9-4974-beed-b92e8d3c5355` |
| 41   | 4    | `666cfc6d-495e-4c41-b418-66d56e422ed0` (cropped edge; upload `e7069959-4740-4ea2-9b1d-101324954e37`) |  | `14a96ba6-670a-4154-a54c-a3f2d99f6754` (6) |
| 4    | 4    | `8b9f5d33-3853-405b-81b7-eeb196b5f476`                  | `9578269a-9391-4865-8657-a6d1657c9435`  | `87e98baf-fc6c-4700-a5a0-a31ad9d6afe5` (7) |
| 5    | 5    | `8d963ace-a58d-4710-af55-a439979c6fbf`                  | `9ab62966-4218-4468-834e-4245b7341992`  | `e0e39e14-061e-4ebe-84ec-e6600833d18c` (9) |
| 61   | 6    | `07800358-c02a-4908-946a-c975c1a24c3b` (cropped flags; upload `de6bc868-201b-4545-be27-61c4aa359f99`) |  | `a8691ad1-0c3e-4635-aa1c-e1e5485f88e0` (8) |
| 6    | 6    | `2a0f9189-7d22-46a2-9fd5-ccbaaa10a278` (pennant removed; upload `d4334114-4b96-49cd-a0b3-0a94fcb76951`) | `593fc3a1-72f1-44fe-a585-c3727cc34682` | `f58f4986-dcc1-498d-b775-1d61952585b2` (8) |
| 7    | 7    | `4bf6474d-6c36-4e2a-bfad-bd36d05e1703` (pennants removed; upload `680540cb-53e7-44e2-acf4-a84b1f6d6ed2`) |  | `6a1a4925-6a69-40c8-b37d-9eb976ba0e2f` (6), zoom 1.06 |
| 71   | 7    | `f12f1464-f97e-4cd8-a2c6-6317bdf5f299` (animated from the original: see below) |  | `343050e5-6632-44e7-8f35-684136ee9a8d` (6), zoom 1.08 |

Working files: `stills/` (used), `stills/*-orig.png` (before crop or retouch), `stills/rejected/`, `shots/rejected/`, `audio/raw/` (narration as downloaded, including the cut-off vo3 take), `check/ledger.txt`.

## Shots and where the second shots come from

Beats 3, 4, 6 and 7 run past 10 s and get two different shots. Each second shot shows only what that beat's narration says:

- Beat 3: shot 31, thin sailors by an empty cooking pot while islanders in outrigger boats watch from a distance ("hunger and mistrust"), then the script's shot 3 (the landing, the people leaving, smoke behind the houses).
- Beat 4: shot 41, a young captain and an Augustinian friar studying a chart on deck ("under his grandson Felipe de Salcedo, with the friar Andrés de Urdaneta as navigator"), then the script's shot 4 (Legazpi on shore by the palisade, the ship leaving: "Legazpi stayed in Cebu").
- Beat 6: shot 61, Maynila as a fortified trading town with Tagalog and Chinese traders and a junk ("a fortified trading town"), then the script's shot 6 (three rulers, two interpreters, Legazpi). The 1570 fighting and burning is not shown.
- Beat 7: the script's shot 7 (a late-16th-century style chart, a galleon and a dotted route arcing east), then shot 71, an islander family on a beach at dusk watching a distant galleon ("To the people of the islands, this was an invasion").

## Retakes and fixes, and why

- **Narration vo3**, take 1: still loud in its last tenth of a second at 9.9 s, so it was cut off. Take 2 (13.1 s, ends in silence) is used. All lines had leading and trailing silence trimmed (raw files in `audio/raw/`).
- **Still 3** (Cebu landing): soldiers walked behind the townspeople with drawn swords pointed toward them (read as pursuit), and a small fire burned on the beach among the walking people. Retaken with the soldiers standing by their boats, a wide empty beach between them and the people leaving, smoke only behind the houses, no flames.
- **Still 4** (San Pedro leaving): pennants at the main masthead and the stern, and a torn paper border. Retaken with bare mastheads and no border.
- **Still 5** (return voyage): the frame showed a second ship; the script says one ship only. Retaken as one ship seen from the water.
- **Still 6** (Maynila meeting): only one interpreter stood between the two sides; the script requires two. Also pennants on background boats. Retaken; the retake has two interpreters (one in Spanish dress, one in Tagalog dress) and one small masthead pennant, which was removed with ffmpeg `delogo`.
- **Still 1**: tiny illegible pseudo-letters on the folded letter, blurred locally (no retake).
- **Still 2**: torn paper border cropped away; fine age cracks remain in the sky, part of the painted look.
- **Still 61**: small red flags on the junk's mastheads, removed by cropping the top of the frame.
- **Still 7**: tiny drawn pennants on the chart's galleon removed with `delogo`; faint smudges remain where they were (a few pixels at 1280).
- **Still 71**: torn paper border; tiny pennants on the distant galleon. The retouched and cropped version was **rejected by Higgsfield's upload moderation** (not retried), so shot 71 was animated from the original generation, and the border is hidden by a 1.08 zoom in the build. The distant galleon's two pennants (about 5 pixels at 1280) remain in the film.
- **Shot 31**, first take: a sailor's brown headscarf turned blue from about 1.8 s. Re-animated with a stiller prompt; the new take keeps its colours.
- **Shot 3**, first take: my error. I passed the rejected still 3 (`c74986dd`) as the start image instead of the retake, so the animation brought back the beach fire and the pursuit. Re-animated from the retake still (`3a8e8762`) at 6 s; the new take shows no flames and the soldiers stay by their boats.
- **Shot 5**: its first submission was refused with "out of credits" while the shared account showed about 900 credits (probably holds from concurrent films). Nothing was submitted or charged; it was resubmitted once and ran.

## Checks made

- Every still viewed at full frame, with close-ups of the letter, mastheads, sails and the chart galleon, against the script's "check before animating" column and "Do not show" list: a notary is present in still 1 and the letter shows no legible text; exactly four ships of two sizes in still 2; no cause shown for the Cebu smoke, no fighting, no bodies; Urdaneta in a friar's habit, Legazpi on shore, not aboard; one ship only, no land in still 5; two interpreters, no stone walls or churches, the rulers standing in still 6; no lettering or recognisable coastline on the chart.
- Every shot checked at five points (start, ¼, ½, ¾, end); shot 31's first take was also checked frame by frame around the colour change, and shot 1's last frame was checked for text on the opened letter (its back is blank).
- Legazpi's face: the sheet took only the face from the 1887 engraving (no plumed helmet). His face, grey beard, dark flat cap, gown and small ruff match the sheet in shots 1, 4 and 6. He wears no armour anywhere.
- Final film: `out/contact.jpg` viewed; every shot appears once and in order; the disclosure is on screen at the start and the end card at the end; a caption (beat 4) and the disclosure checked at full size. Loudness −16.2 LUFS. Poster and both loop thumbnails viewed.
- Narration matches the script's Voiceover column word for word (film.json `narration`). Lengths are plausible (about 2.2–2.4 words a second after trimming). The voice and the music were not listened to (no audio playback here); the music was checked by length (77.0 s) and level (about −17 to −21 dB mean through the film, about −38 dB over the last seconds).

## For the editor to look at

- Filipino dress, houses and boats are interpretation from general knowledge, not checked against a Philippine source (the script asks for that check): Visayan and Tagalog people in cotton jackets, wrap skirts, headcloths and gold ornaments; the rulers of Maynila in long embroidered robes and patterned headcloths; houses on stilts with thatched roofs; outrigger boats. Shot 71's young man is bare-chested.
- Shot 61: Chinese traders are recognisable (long robes, topknots); Japanese traders, named in the script, are not clearly distinguishable.
- Andrés de Urdaneta's age is not in the legend file. He was drawn as a man in his late fifties, from general knowledge that he was born around 1508; this was not checked against the sources.
- The Spanish interpreter in shot 6 wears a sword and rests his hand on its hilt late in the shot (never drawn). The rulers' attendants are not shown; one ruler wears a sheathed blade at his sash.
- Shot 1: a second small piece of red wax appears on the table near the end (reads as the broken seal). One friar in the background holds a quill.
- The small pataches in shot 2 are drawn with three masts; two would be more typical.
- Still 7's chart route uses a dotted line with an arrowhead, a slightly later map convention; its compass rose has a fleur-de-lis, which is period-appropriate.
- Faint retouch smudges on the chart galleon (shot 7), a pennant smudge on a masthead in shot 6, and two ~5-pixel pennants on the distant galleon in shot 71.
- Only two story-mode loops (Moment, Legacy); see above.
- The total is about 212 credits, just over the 210 target and under the 220 stop line.
