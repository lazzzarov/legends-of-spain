# YouTube upload kit: Bernardino de Sahagún film

Not yet approved by the editor. Once approved, upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                        |
| ------------------ | ----------------------------------------------------------- |
| Video              | `bernardino-de-sahagun-film-16x9.mp4`                       |
| Thumbnail          | `poster.jpg` (1280×720)                                     |
| Subtitles, English | `video.en.vtt`                                              |
| Optional Short     | `bernardino-de-sahagun-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Twelve Books: Sahagún, the Nahua scholars and the Florentine Codex | Legends of Spain
```

## Description

```
In 1577 a royal order demanded that Fray Bernardino de Sahagún's manuscripts be collected. For thirty years he had worked at Tlatelolco with Nahua scholars such as Antonio Valeriano and Martín Jacobita, who wrote in Nahuatl, and with Nahua artists who painted the pages. The aim was missionary. Between 1575 and 1577, while epidemic disease ravaged central Mexico, their twelve books, today's Florentine Codex, were completed.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no portrait of Sahagún made in his lifetime is known, and none of his Nahua collaborators. The codex pages shown being painted are invented illustrations, not pages of the real manuscript. Every line of the narration comes from the sourced chapter on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/bernardino-de-sahagun/

Chapters
0:00 A royal order · Tlatelolco, 1536
0:23 A missionary project · the Nahua makers
0:46 Papers scattered, 1573 · the twelve books, 1575–1577
1:02 A collective work

Sources
- Pedro Borges Morán, "Bernardino de Ribeira (Bernardino de Sahagún)", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/38812-bernardino-de-ribeira
- Kim Richter and Alicia Maria Houtrouw, "Creating the Digital Florentine Codex / Códice Florentino Digital", Getty Research Institute, 2024: https://www.getty.edu/research/tools/vocabularies/00000_richter_houtrouw_digital_flo_co_20241024.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions an epidemic and a project to suppress a religion). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Bernardino de Sahagún, Florentine Codex, Códice Florentino, Nahuatl, Nahua, Tlatelolco, Antonio Valeriano, Colegio de Santa Cruz, New Spain, Spanish history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/bernardino-de-sahagun.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
