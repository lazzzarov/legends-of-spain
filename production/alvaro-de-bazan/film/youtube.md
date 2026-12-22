# YouTube upload kit — Álvaro de Bazán film

Awaiting the editor's review of the film. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                          |
| ------------------ | ------------------------------------------------------------- |
| Video              | `alvaro-de-bazan-film-16x9.mp4`                               |
| Thumbnail          | `poster.jpg` (1280×720)                                       |
| Subtitles, English | `video.en.vtt`                                                |
| Optional Short     | `alvaro-de-bazan-film-9x16.mp4` (same title with "#Shorts")   |

## Title

```
From the Sea: Álvaro de Bazán and the Azores campaign, 1582–1583 | Legends of Spain
```

## Description

```
Off the Azores on 26 July 1582, Álvaro de Bazán faced a French fleet larger than his own. After some five hours of gunfire and boarding, the French flagship surrendered. The victory ended in mass executions of the French prisoners, carried out on the king's orders. The next year Bazán came back with galleys and purpose-built landing barges whose bows dropped into ramps, and his troops stormed the beach of las Molas on Terceira.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: the face is guided by a posthumous engraving made two centuries after his death. Every line of the narration comes from the sourced chapter on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/alvaro-de-bazan/

Chapters
0:00 Off the Azores, 26 July 1582
0:13 The Azores and the battle off São Miguel
0:26 Vila Franca, São Miguel
0:41 The landing barges and Terceira, 26 July 1583
1:02 Legacy

Sources
- Hugo O'Donnell y Duque de Estrada, "Álvaro de Bazán y Guzmán", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/5632-alvaro-de-bazan-y-guzman
- Alfredo González Molina, "…Y en la tercera, el francés". Una visión diferente de la figura de Álvaro de Bazán y la campaña de las Terceras (1581–1583), Revista General de Marina, tomo 291 (August–September 2026): https://armada.defensa.gob.es/archivo/rgm/2026/08-09/rgmagosep2026.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions mass executions, forced labour and death). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Álvaro de Bazán, Marquis of Santa Cruz, Azores, Terceira, São Miguel, 1582, 1583, amphibious landing, Spanish history, naval history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/alvaro-de-bazan.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
