# YouTube upload kit — Francisco Javier Balmis film

Awaiting the editor's review of the film. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                                   |
| ------------------ | ---------------------------------------------------------------------- |
| Video              | `francisco-javier-balmis-film-16x9.mp4`                                |
| Thumbnail          | `poster.jpg` (1280×720)                                                |
| Subtitles, English | `video.en.vtt`                                                         |
| Optional Short     | `francisco-javier-balmis-film-9x16.mp4` (same title with "#Shorts")    |

## Title

```
Arm to Arm: Balmis, Isabel Zendal and the Smallpox Vaccine Expedition, 1803–1806 | Legends of Spain
```

(99 characters.)

## Description

```
In 1803 a smallpox vaccine existed, but attempts to ship it in sealed glass had failed. Francisco Javier Balmis, a surgeon from Alicante, had not invented it; his idea was to move it alive, from arm to arm, in children. On 30 November 1803 the María Pita left A Coruña with 22 foundling boys aged three to nine. Nobody asked their consent. Isabel Zendal cared for them. Nearing Venezuela only one child still carried live vaccine; in Caracas it took hold and the expedition split, José Salvany leading a team south. Balmis went on through Mexico and crossed the Pacific with 26 Mexican children, reaching Manila in April 1805. The children paid a price: the Galician boys were left in a Mexico City poorhouse and never returned to Spain. Vaccination boards kept the vaccine alive.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: Balmis's face is loosely guided by an engraved portrait of about 1800 whose provenance is unverified, and no portrait of Isabel Zendal or José Salvany is used, so their faces are invented. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/francisco-javier-balmis/

Chapters
0:00 A fragile vaccine and Balmis's plan, 1803
0:17 A Coruña, 30 November 1803
0:31 The chain nearly breaks; Caracas, 8 May 1804
0:44 Across the Pacific to Manila, and the price the children paid
1:04 Vaccination boards and a shared legacy

Sources
- Emilio Balaguer Perigüell, "Francisco Javier Balmis Berenguer", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/4765-francisco-javier-balmis-berenguer
- José Tuells and José Luis Duro-Torrijos, "The journey of the vaccine against smallpox: one expedition, two oceans, three continents, and thousands of children", Gaceta Médica de México 151 (2015), 388–397: https://www.anmm.org.mx/GMM/2015/n3_english/2331AX153_151_2015_UK3_388-397.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it deals with children used without consent, disease and a death). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Francisco Javier Balmis, Isabel Zendal, José Salvany, Balmis expedition, Royal Philanthropic Vaccine Expedition, smallpox vaccine, history of vaccination, María Pita, A Coruña, history of medicine, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/francisco-javier-balmis.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
