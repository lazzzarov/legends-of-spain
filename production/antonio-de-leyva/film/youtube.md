# YouTube upload kit — Antonio de Leyva film

Awaiting the editor's review. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                          |
| ------------------ | ------------------------------------------------------------- |
| Video              | `antonio-de-leyva-film-16x9.mp4`                              |
| Thumbnail          | `poster.jpg` (1280×720)                                       |
| Subtitles, English | `video.en.vtt`                                                |
| Optional Short     | `antonio-de-leyva-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Winter at Pavia: Antonio de Leyva and the siege of 1524–25 | Legends of Spain
```

## Description

```
In the winter of 1524 the defenders of Pavia had no food to spare and no money. Francis I of France had retaken Milan and besieged the city. Antonio de Leyva kept a hungry, unpaid, largely German garrison together for four months, until an imperial relief army attacked on 24 February 1525. Leyva, ill that day, was carried to the gate in a chair to lead the sortie. Within hours the French king was a prisoner.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: Leyva's face is loosely guided by an engraving made some sixty years after his death. Every line of the narration comes from the sourced chapters on our site. The victory belonged to a multinational imperial army, and the battle plan was Pescara's.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/antonio-de-leyva/

Chapters
0:00 The French besiege Pavia · October 1524
0:15 Assaults, floods and church silver · winter 1524–25
0:37 The park of Mirabello and the sortie · 24 February 1525
0:55 Within hours

Sources
- Vicente Alonso Juanola, "Antonio de Leiva", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/25978-antonio-de-leiva
- César Muro Benayas, "Batalla de Pavía", Academia de las Ciencias y las Artes Militares (2025): https://www.acami.es/wp-content/uploads/2025/02/Batalla-de-Pavia-web.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (a siege and a battle, though nothing graphic is shown). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Antonio de Leyva, Antonio de Leiva, Pavia, Battle of Pavia, 1525, Francis I, Italian Wars, Spanish history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/antonio-de-leyva.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```
