# YouTube upload kit — Miguel López de Legazpi film

Awaiting the editor's review. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                                |
| ------------------ | ------------------------------------------------------------------- |
| Video              | `miguel-lopez-de-legazpi-film-16x9.mp4`                             |
| Thumbnail          | `poster.jpg` (1280×720)                                             |
| Subtitles, English | `video.en.vtt`                                                      |
| Optional Short     | `miguel-lopez-de-legazpi-film-9x16.mp4` (same title with "#Shorts") |

## Title

```
The Sealed Orders: Miguel López de Legazpi and the way back across the Pacific | Legends of Spain
```

## Description

```
In November 1564, four days out from the port of Navidad, Miguel López de Legazpi opened the sealed orders he had carried from Mexico. They named the Philippines, and no ship had yet found a way back east to America. In the islands his expedition met hunger and mistrust; at Cebu his troops landed, the people fled and about a hundred houses burned. In June 1565 he sent the San Pedro home under his grandson Felipe de Salcedo, with the friar Andrés de Urdaneta as navigator, and it reached Acapulco in October: the route that galleons would use until 1815. In 1571 Legazpi founded Spanish Manila on the site of Maynila, a fortified trading town that was already there. To the people of the islands, this was an invasion.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: no portrait of Legazpi from life is known, and the fires at Cebu and Maynila are not shown in close-up or blamed on anyone the sources do not name. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/miguel-lopez-de-legazpi/

Chapters
0:00 The sealed orders · The Pacific, 1564
0:13 Cebu, April 1565
0:25 Cebu, 1 June 1565 · Acapulco, 8 October 1565
0:45 Manila, 24 June 1571
1:00 The galleon route, and the other side

Sources
- Leoncio Cabrero Fernández, "Miguel López de Legazpi", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/26616-miguel-lopez-de-legazpi
- Emma Helen Blair and James Alexander Robertson (eds.), The Philippine Islands, 1493–1803, vol. II (1903), Project Gutenberg: https://www.gutenberg.org/ebooks/13280

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions towns burned and an invasion). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Miguel López de Legazpi, Andrés de Urdaneta, tornaviaje, Manila galleon, Cebu, Maynila, Manila 1571, Philippines history, Spanish history, Pacific, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/miguel-lopez-de-legazpi.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
