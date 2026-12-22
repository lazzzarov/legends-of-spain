# YouTube upload kit — Francisco Pizarro film

Awaiting the editor's review. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                          |
| ------------------ | ------------------------------------------------------------- |
| Video              | `francisco-pizarro-film-16x9.mp4`                             |
| Thumbnail          | `poster.jpg` (1280×720)                                       |
| Subtitles, English | `video.en.vtt`                                                |
| Optional Short     | `francisco-pizarro-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Square at Cajamarca: Francisco Pizarro and the capture of Atahualpa | Legends of Spain
```

## Description

```
On 16 November 1532, fewer than two hundred Spaniards hid around the great square of Cajamarca. Atahualpa, fresh from victory in a war of succession, was carried in on a gilded litter amid thousands of attendants. By the account of Pizarro's own secretary, no one raised a weapon against the Spaniards; he estimated some two thousand killed. It was an ambush, not a battle, inside an Andean world already divided, where some peoples sided with the newcomers.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no portrait of Pizarro or Atahualpa from life is known. The killing itself is not shown. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/francisco-pizarro/

Chapters
0:00 Cajamarca, 1532 · Toledo, 26 July 1529
0:19 The Andes, 1532
0:32 Cajamarca, 16 November 1532
0:42 By the account of Pizarro's secretary, Francisco de Xerez
0:55 Ransom, execution, and what followed

Sources
- Héctor López Martínez, "Francisco Pizarro González", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/36098-francisco-pizarro-gonzalez
- Francisco de Xerez, Verdadera relación de la conquista del Perú (1534), digital transcription: https://www.biblioteca-antologica.org/es/wp-content/uploads/2019/08/LOPEZ-DE-XEREZ-Verdadera-relaci%C3%B3n-de-la-conquista-del-Per%C3%BA.pdf

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it describes a massacre and an execution). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Francisco Pizarro, Atahualpa, Cajamarca, 1532, Inca, Peru, conquest of Peru, Spanish history, Andean history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/francisco-pizarro.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
