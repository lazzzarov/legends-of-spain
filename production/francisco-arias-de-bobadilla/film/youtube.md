# YouTube upload kit — Francisco Arias de Bobadilla film

Awaiting the editor's review. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                                  |
| ------------------ | --------------------------------------------------------------------- |
| Video              | `francisco-arias-de-bobadilla-film-16x9.mp4`                          |
| Thumbnail          | `poster.jpg` (1280×720)                                               |
| Subtitles, English | `video.en.vtt`                                                        |
| Optional Short     | `francisco-arias-de-bobadilla-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Night the Water Froze: Francisco Arias de Bobadilla at Empel, 1585 | Legends of Spain
```

## Description

```
Late in 1585 a Spanish tercio under Francisco Arias de Bobadilla crossed the Maas into the Bommelerwaard, an island between two rivers, looking for winter quarters. Philip of Hohenlohe arrived with a Dutch fleet and cut the dykes. Stranded on higher ground at Empel, short of food, the soldiers failed again and again to break out, until a hard frost on the night of 7 December made Hohenlohe pull back. Spanish accounts describe an attack across the ice at dawn; Dutch-based accounts stress the escape. The finding of a painting of the Immaculate Conception is Spanish tradition, not a documented event, and the "miracle" is a matter of faith.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no verified portrait of Bobadilla is known, so his face is never shown. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/francisco-arias-de-bobadilla/

Chapters
0:00 Late 1585: into the Bommelerwaard
0:20 The dykes are cut; stranded at Empel
0:37 Spanish tradition, and the night of 7 December 1585
1:01 What is documented, and what is faith

Sources
- Patrick Williams, "Arias de Bobadilla, Francisco. Conde de Puñonrostro (IV)", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/4242
- Bossche Encyclopedie, "Empel, gemeente 's-Hertogenbosch — Parochiekerk H. Landelinus (O.L. Vrouw van Empel)": https://www.bossche-encyclopedie.nl/overig/kapellen/kapel%20oud-empel.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

`build`'s chapter hint has seven entries (0:00, 0:07, 0:20, 0:27, 0:37, 0:44, 1:01). Beats 1, 3 and 5 are each under 10 s, which YouTube does not allow for a chapter, so they are merged: beats 1–2, 3–4 and 5–6. The tradition caption still appears on screen during beat 5.

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it concerns a war and a siege by flood). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Francisco Arias de Bobadilla, Empel, Miracle of Empel, 1585, Bommelerwaard, tercio, Army of Flanders, Eighty Years' War, Hohenlohe, Spanish history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/francisco-arias-de-bobadilla.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```
