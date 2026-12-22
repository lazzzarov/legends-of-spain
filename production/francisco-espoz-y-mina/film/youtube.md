# YouTube upload kit — Francisco Espoz y Mina film

Awaiting the editor's review of the film. Upload from your own YouTube account (decision D5), then send Claude the video's 11-character id (the part after `watch?v=` or `youtu.be/`).

## Files (in `out/`)

| Upload as          | File                                                                |
| ------------------ | ------------------------------------------------------------------- |
| Video              | `francisco-espoz-y-mina-film-16x9.mp4`                              |
| Thumbnail          | `poster.jpg` (1280×720)                                             |
| Subtitles, English | `video.en.vtt`                                                      |
| Optional Short     | `francisco-espoz-y-mina-film-9x16.mp4` (same title with "#Shorts")  |

## Title

```
Behind the Lines: Espoz y Mina and the Guerrilla War in Navarre, 1810–1814 | Legends of Spain
```

(93 characters.)

## Description

```
On 29 March 1810 French troops surprised the Navarrese guerrillas at Labiano and captured their leader, Javier Mina. His uncle Francisco Espoz escaped with six men, who chose him as chief although he had never commanded; soon some 400 more followed. To pay and feed his men without plundering he set up customs posts, collected taxes and tithes, and ran hospitals and courts. On 25 May 1811 he ambushed a French convoy in the Arlabán pass, each man with a single cartridge, and around 1,000 Spanish and British prisoners were freed. That order rested on coercion: priests and mayors were made to inform for him, and the war was brutal on both sides. Guerrillas alone did not drive out the French; the decisive victory at Vitoria in 1813 was won by Wellington's allied army, with Espoz pinning down French forces. Peace brought no reward. In 1814 he marched on Pamplona in a failed coup; his officers refused to follow, and he fled to France.

This is an AI-generated historical dramatization. The pictures are painted interpretations, not likenesses: Espoz y Mina's face is guided by an anonymous portrait of about 1815–1823 (Museo del Romanticismo, Madrid), and every other figure is imagined. Every line of the narration comes from the sourced chapters on our site.

Read the full story, with sources, myths and "the other side":
https://lazzzarov.github.io/legends-of-spain/legends/francisco-espoz-y-mina/

Chapters
0:00 Labiano, Navarre, 29 March 1810
0:17 Customs posts, taxes and courts, 1810–1811
0:27 The Arlabán pass, 25 May 1811
0:41 Coercion, 1811, and Vitoria, 1813
1:05 Pamplona, 1814, and exile

Sources
- Andrés Cassinello Pérez, "Francisco Espoz y Mina Ilundain", Diccionario Biográfico Español (Real Academia de la Historia): https://historia-hispanica.rah.es/biografias/14585-francisco-espoz-y-mina-ilundain
- José M. Portillo Valdés, "La venganza de don Quijote. Los orígenes de la guerrilla en España" (review of Charles J. Esdaile, España contra Napoleón), Revista de Libros, 2007: https://www.revistadelibros.com/la-guerrilla-durante-la-guerra-de-la-independencia-espanola/

Made with Higgsfield (Nano Banana, Kling 3.0, Seed Audio, ElevenLabs Music). Narration text CC BY-SA 4.0.
Legends of Spain is an open-source storybook: https://github.com/lazzzarov/legends-of-spain
```

## Settings

- **Altered or synthetic content:** answer **Yes**. The film is AI-generated and shows historical events that were not filmed; YouTube asks creators to disclose this, and Higgsfield's terms require disclosure too.
- **Audience:** "No, it's not made for kids" (it mentions war, coercion and a coup). Change it if you prefer.
- **Category:** Education.
- **Language:** English; caption language: English.
- **Tags:** Francisco Espoz y Mina, Espoz y Mina, Peninsular War, Spanish War of Independence, guerrilla, Navarre, Javier Mina, Arlabán pass, battle of Vitoria 1813, Pamplona 1814, Spanish history, Legends of Spain, AI-generated history.
- **Visibility:** Public, or Unlisted if you want to watch it on the site first. The site's embed works with either.
- **Comments:** your choice.

## After upload

Send Claude the video id. Claude then sets, in `src/content/legends/francisco-espoz-y-mina.yaml`:

```yaml
video:
  status: published
  provider: youtube
  src: <11-character id>
```

The site plays it through the privacy-friendly youtube-nocookie player, only after the visitor presses play, with the captions and transcript already in place.
