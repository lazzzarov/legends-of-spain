# YouTube upload kit: Hernán Cortés film

Not yet approved by the editor. Once approved, upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                |
| ------------------ | --------------------------------------------------- |
| Video              | `hernan-cortes-film-16x9.mp4`                       |
| Thumbnail          | `poster.jpg` (1280×720)                             |
| Subtitles, English | `video.en.vtt`                                      |
| Optional Short     | `hernan-cortes-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
Many Hands: Hernán Cortés and the fall of Tenochtitlan | Legends of Spain
```

## Description

```
In July 1520 a battered Spanish force limped into Tlaxcala, and the city's rulers decided whether it would eat. The war that followed was won by an Indigenous coalition, by the interpreter Malintzin and by smallpox, not by one captain. The film names the massacres at Cholula and at the festival of Toxcatl, and ends with the fall of Tenochtitlan on 13 August 1521.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: Cortés's face is loosely guided by a drawing made in his lifetime (Christoph Weiditz, 1529), and no portrait of Malintzin from life is known. Every line of the narration comes from the sourced chapter on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/hernan-cortes/

Chapters
0:00 Tlaxcala, 1520 · Cuba, February 1519
0:21 Tlaxcala, Cholula and Toxcatl, 1519–1520
0:40 The night flight and the siege, 1520–1521
1:05 Many hands

Sources
- Bartolomé Bennassar, "Hernán Cortés", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/12255-hernan-cortes
- Federico Navarrete, "Cómo funcionaba la coalición interétnica que conquistó México-Tenochtitlan", Noticonquista, IIH-UNAM, 2021: https://www.noticonquista.unam.mx/sites/default/files/2021-06/navarrete-coalicion-interetnica-final.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it names massacres, slavery and an epidemic). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Hernán Cortés, Malintzin, La Malinche, Tlaxcala, Tenochtitlan, Mexica, Aztec, conquest of Mexico, 1521, Spanish history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/hernan-cortes.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```
