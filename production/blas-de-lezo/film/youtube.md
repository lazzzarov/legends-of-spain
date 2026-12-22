# YouTube upload kit — Blas de Lezo film

Awaiting the editor's review of the film. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                        |
| ------------------ | ----------------------------------------------------------- |
| Video              | `blas-de-lezo-film-16x9.mp4`                                |
| Thumbnail          | `poster.jpg` (1280×720)                                     |
| Subtitles, English | `video.en.vtt`                                              |
| Optional Short     | `blas-de-lezo-film-9x16.mp4` (same title with "#Shorts")    |

## Title

```
The City That Would Not Fall: Blas de Lezo and the siege of Cartagena de Indias, 1741 | Legends of Spain
```

## Description

```
On 15 March 1741 the walls of Cartagena de Indias sighted Admiral Edward Vernon's British fleet, well over a hundred sail. Against it the port had six Spanish warships under Blas de Lezo, a few thousand regulars and militiamen, and a chain of forts. Bocachica held for more than two weeks before the British broke through; on 20 April their assault on San Felipe de Barajas failed, the ladders too short for the walls; and with disease killing the attackers in thousands, they sailed away on 20 May. Lezo did not command alone: Viceroy Sebastián de Eslava held supreme command, and engineers, regular troops, militia, pardo companies and Indigenous soldiers manned the walls. Lezo died in Cartagena on 7 September 1741.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: Lezo's face is guided by an 1853 copy of a family portrait in the Museo Naval, Madrid, and no likeness of Eslava survives in our sources. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/blas-de-lezo/

Chapters
0:00 Vernon's fleet and Cartagena's defenders, March 1741
0:19 Bocachica
0:29 A shared defence: Viceroy Eslava and the garrison
0:46 San Felipe de Barajas, 20 April 1741
0:56 The British withdraw, 20 May 1741, and legacy

Sources
- Gonzalo M. Quintero Saravia, "Lezo y Olavarrieta, Blas de", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/25445
- Manuel Lucena Salmoral, "Eslava y Lassaga, Sebastián de. Marqués de la Real Defensa (I)", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/14832

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions a siege, disease and death). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Blas de Lezo, Cartagena de Indias 1741, siege of Cartagena, War of Jenkins' Ear, Sebastián de Eslava, Edward Vernon, San Felipe de Barajas, Bocachica, Spanish naval history, Colombian history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/blas-de-lezo.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
