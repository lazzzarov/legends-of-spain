# YouTube upload kit — Francisco de Orellana film

Awaiting the editor's review. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                              |
| ------------------ | ----------------------------------------------------------------- |
| Video              | `francisco-de-orellana-film-16x9.mp4`                             |
| Thumbnail          | `poster.jpg` (1280×720)                                           |
| Subtitles, English | `video.en.vtt`                                                    |
| Optional Short     | `francisco-de-orellana-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The River Will Not Let Us Go: Francisco de Orellana down the Amazon | Legends of Spain
```

## Description

```
In 1541 Gonzalo Pizarro's expedition was starving east of the Andes. On 26 December Francisco de Orellana took a small brigantine and canoes downstream to look for food, meaning to come back. The current would not let them. On 26 August 1542, two boats left the river mouth for the Atlantic. Orellana did not discover the river: millions of Indigenous people already lived along it, and its peoples met the strangers with gifts in some places and war in others.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no portrait of Orellana from life is known, and the face is only loosely guided by a modern bust in Trujillo. The fighting is stated, not shown. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/francisco-de-orellana/

Chapters
0:00 Starving east of the Andes · Coca river, 26 December 1541
0:20 Early 1542: the current
0:30 Lands of Aparia · The river had owners
0:48 The Atlantic, 26 August 1542 · The river's peoples

Sources
- Mariano Cuesta Domingo, "Francisco de Orellana", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/33875-francisco-de-orellana
- Gaspar de Carvajal, Descubrimiento del río de las Amazonas (ed. José Toribio Medina, Seville, 1894): https://archive.org/details/descubrimientod00carvgoog

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions starvation, war, deaths and the seizing of villages). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Francisco de Orellana, Amazon, Amazon river, Gaspar de Carvajal, 1542, Spanish history, Age of Exploration, Indigenous Amazonia, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/francisco-de-orellana.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
