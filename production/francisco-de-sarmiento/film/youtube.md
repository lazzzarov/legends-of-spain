# YouTube upload kit — Francisco de Sarmiento film

Awaiting the editor's review. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                         |
| ------------------ | ------------------------------------------------------------ |
| Video              | `francisco-de-sarmiento-film-16x9.mp4`                       |
| Thumbnail          | `poster.jpg` (1280×720)                                      |
| Subtitles, English | `video.en.vtt`                                               |
| Optional Short     | `francisco-de-sarmiento-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Offer at Castelnuovo: Francisco de Sarmiento and the siege of 1539 | Legends of Spain
```

## Description

```
On 23 July 1539 the Spanish garrison of Castelnuovo, on the Bay of Kotor, was offered safe passage and twenty ducats a man to leave. Their commander, Francisco de Sarmiento, put the offer to his captains, and they to their officers. Two survivors later swore to the answer: they would rather die. For a fortnight the Ottoman guns pounded the town; by 7 August the defences had given way.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no portrait of Sarmiento, contemporary or later, is known, so his face is never shown. Every line of the narration comes from the sourced chapter on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/francisco-de-sarmiento/

Chapters
0:00 The letter, 23 July 1539
0:10 Castelnuovo, Bay of Kotor, 1538
0:20 July 1539: no relief
0:29 The council: as sworn by two survivors
0:44 7 August 1539: according to Alcaraz and Tapia
0:56 The captives, and the council's answer

Sources
- Juan Luis Sánchez Martín, "Francisco Sarmiento de Mendoza y Manuel", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/41145-francisco-sarmiento-de-mendoza-y-manuel
- José M. Floristán, "Relación del asedio y toma de Castelnuovo (1539)", Cuadernos de Filología Clásica. Estudios griegos e indoeuropeos 33 (2023), with the full sworn statement of Juan de Alcaraz and Juan de Tapia: https://revistas.ucm.es/index.php/CFCG/article/view/90323

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

The bombardment beat (0:38, "July–August 1539") is only about 6 s long, so it is merged into the council chapter, which YouTube requires to be at least 10 s.

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions a siege, death and captivity). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Francisco de Sarmiento, Castelnuovo, Herceg Novi, Bay of Kotor, siege of Castelnuovo, 1539, tercio, Barbarossa, Spanish history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/francisco-de-sarmiento.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```
