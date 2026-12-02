# YouTube upload kit — Elcano pilot film

Approved by the editor on 2 December 2026. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                               |
| ------------------ | -------------------------------------------------- |
| Video              | `elcano-film-16x9.mp4`                             |
| Thumbnail          | `poster.jpg` (1280×720)                            |
| Subtitles, English | `video.en.vtt`                                     |
| Optional Short     | `elcano-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Long Way Home: Juan Sebastián Elcano and the first voyage round the world | Legends of Spain
```

## Description

```
In 1521, Magellan's expedition was falling apart. A ship's master named Juan Sebastián Elcano took the Victoria home the long way: west, through Portuguese waters, without calling at any port. Sixty men set out from the Moluccas. Eighteen reached Sanlúcar on 6 September 1522.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no portrait of Elcano from life exists. Every line of the narration comes from the sourced chapter on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/juan-sebastian-elcano/

Chapters
0:00 The expedition falls apart · Mactan, 1521
0:20 Tidore: the Victoria goes home alone
0:36 Nine weeks off the Cape of Good Hope
0:50 Cape Verde
1:02 Sanlúcar, 6 September 1522

Sources
- Manuel Lucena Salmoral, "Juan Sebastián Elcano", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/15208-juan-sebastian-elcano
- Antonio Pigafetta, The First Voyage Round the World by Magellan (trans. Lord Stanley of Alderley): https://www.gutenberg.org/ebooks/74723

Made with Higgsfield (Nano Banana, Kling 3.0, Seedance 2.5, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions death, scurvy and slavery). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Juan Sebastián Elcano, Magellan, Victoria, circumnavigation, 1522, Spanish history, Age of Exploration, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/juan-sebastian-elcano.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
