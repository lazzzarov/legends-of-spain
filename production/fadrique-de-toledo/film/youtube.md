# YouTube upload kit — Fadrique de Toledo film

Awaiting the editor's review of the film. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                              |
| ------------------ | ----------------------------------------------------------------- |
| Video              | `fadrique-de-toledo-film-16x9.mp4`                                |
| Thumbnail          | `poster.jpg` (1280×720)                                           |
| Subtitles, English | `video.en.vtt`                                                    |
| Optional Short     | `fadrique-de-toledo-film-9x16.mp4` (same title with "#Shorts")    |

## Title

```
Two Crowns, One Fleet: Fadrique de Toledo and the recapture of Bahia, 1625 | Legends of Spain
```

## Description

```
In May 1624 the Dutch West India Company seized Salvador, capital of Portuguese Brazil, in less than a day. Portugal and Castile then shared a king, and together they raised an armada of Castilian, Portuguese and Neapolitan forces. Fadrique de Toledo sailed from Cádiz on 14 January 1625, joined the Portuguese squadron of Manuel de Meneses at Cape Verde, and after 74 days at sea entered the Bay of All Saints. The Dutch garrison surrendered on 30 April, and the armada entered Salvador on 1 May. It was a joint Iberian victory, not a purely Spanish one, and the film also looks at the enslaved Africans of the sugar colony and at the Portuguese view of the campaign.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: the face is guided by Juan Bautista Maíno's painting, finished after his death, and Maíno's surrender scene itself is not shown because it is not in the accounts. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/fadrique-de-toledo/

Chapters
0:00 Salvador falls, May 1624
0:11 Castile and Portugal, one king
0:22 Cádiz, 14 January 1625
0:36 The Bay of All Saints and the surrender, 1625
0:49 Bahia, a sugar colony
1:04 Legacy

Sources
- Rafael Rodríguez-Moñino Soriano, "Toledo Osorio, Fadrique de. Marqués de Villanueva de Valdueza (I)", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/42934
- Irene Vicente Martín, "Fadrique de Toledo Osorio", BRASILHIS Dictionary, Universidad de Salamanca: https://brasilhisdictionary.usal.es/en/fadrique-alvarez-de-toledo-osorio-2-2/

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions slavery, a siege and a condemnation). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Fadrique de Toledo, Bahia 1625, Salvador da Bahia, Jornada do Brasil, Bay of All Saints, Iberian Union, Dutch West India Company, Spanish history, Portuguese history, naval history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/fadrique-de-toledo.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
