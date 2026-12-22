"""Build a Legends of Spain film from generated shots, narration and music.

Each film lives in production/<slug>/film/ with this layout:

    film.json         the cut: beats, shots, captions, loops (see FILM_PIPELINE.md)
    stills/<n>.png    keyframe stills (working files, not in git)
    shots/<n>.mp4     animated shots
    audio/vo<k>.wav   one narration line per beat, in order
    audio/music.mp3   the score
    out/              everything this script writes

Commands (run from the repository root; needs ffmpeg and ffprobe on PATH):

    python production/tools/film.py plan <slug>      seconds each beat needs, from the narration
    python production/tools/film.py build <slug>     the film, captions, transcript, poster
    python production/tools/film.py check <slug>     contact sheet, one frame every 2.5 s
    python production/tools/film.py loops <slug>     site loops and poster into public/ and src/assets/
    python production/tools/film.py vertical <slug>  phone film (9:16, web size) and poster into public/media/<slug>/

The vertical film is rebuilt from the shots, not cropped from the master, so the disclosure, captions and
end card are laid out for a phone. Each shot is cropped around its busiest region (faces, ships, figures
rather than sky or sea). Override per shot with a fourth item in film.json: a number 0-1 for the crop's
horizontal centre, or "fit" to show the whole frame over a blurred copy (maps, panoramas).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W, H, FPS = 1280, 720, 24
FONT = "C\\:/Windows/Fonts/georgia.ttf"
FONT_I = "C\\:/Windows/Fonts/georgiai.ttf"
VO_TEMPO = 1.06  # a touch quicker than the voice's natural pace
LEAD, TAIL = 0.5, 0.7  # silence before and after each line inside its beat
XFADE = 0.6  # dissolve between beats
END_CARD = 4.0
MAX_SLOW = 1.4  # a beat may slow its shots this much; beyond that it needs another shot
MIN_SHOT = 2.0  # a cut shorter than this doesn't read as a shot
LOOP_SECONDS = 7  # source seconds per loop; the result is one second shorter and seamless


def run(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True)


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        check=True, capture_output=True, text=True,
    ).stdout
    return float(json.loads(out)["format"]["duration"])


def ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


class Film:
    def __init__(self, slug):
        self.slug = slug
        self.dir = ROOT / "production" / slug / "film"
        self.cfg = json.loads((self.dir / "film.json").read_text(encoding="utf-8"))
        self.beats = self.cfg["beats"]
        self.out = self.dir / "out"
        self.tmp = self.out / "tmp"
        self.tmp.mkdir(parents=True, exist_ok=True)

    def text_file(self, name, text):
        path = self.tmp / f"{name}.txt"
        path.write_text(text, encoding="utf-8")
        return str(path).replace("\\", "/").replace(":", "\\:")

    def narration(self):
        """Tempo-adjusted narration lines and their lengths."""
        lines = []
        for i in range(1, len(self.beats) + 1):
            src = self.dir / "audio" / f"vo{i}.wav"
            if not src.exists():
                raise SystemExit(f"missing narration line: {src}")
            dst = self.tmp / f"vo{i}.wav"
            run("-i", str(src), "-filter:a", f"atempo={VO_TEMPO},aresample=48000", "-ac", "2", str(dst))
            lines.append((dst, duration(dst)))
        return lines

    @staticmethod
    def beat_lengths(lines):
        return [max(LEAD + d + TAIL, 5.0) for _, d in lines]


def plan_shots(shots, length):
    """Seconds of footage to take from each shot, and the slow-down factor."""
    available = sum(shot[1] for shot in shots)
    if available >= length:
        taken = [shot[1] for shot in shots[:-1]]
        taken.append(length - sum(taken))
        if taken[-1] < MIN_SHOT:
            taken = [shot[1] * length / available for shot in shots]
        return taken, 1.0
    return [shot[1] for shot in shots], length / available


def cmd_plan(film):
    lines = film.narration()
    lengths = film.beat_lengths(lines)
    print("beat  needs   shots now   advice")
    for i, (beat, length) in enumerate(zip(film.beats, lengths), start=1):
        shots = beat.get("shots", [])
        have = sum(s[1] for s in shots)
        if not shots:
            advice = "one shot" if length <= 10 else f"two different shots (e.g. {length / 2 + 1:.0f} s + {length / 2 + 1:.0f} s)"
        elif have >= length:
            advice = "ok"
        elif length / have <= MAX_SLOW:
            advice = f"ok, played {length / have:.2f}x slower"
        else:
            advice = f"short by {length - have * MAX_SLOW:.1f} s: add a different shot"
        print(f"{i:>4}  {length:5.1f}s  {have:7.1f}s   {advice}")
    total = sum(lengths) - XFADE * (len(lengths) - 1) + END_CARD - XFADE
    print(f"film about {total:.0f} s (target 45-90 s)")


def cmd_build(film):
    lines = film.narration()
    lengths = film.beat_lengths(lines)
    starts, t = [], 0.0
    for length in lengths:
        starts.append(t)
        t += length - XFADE
    film_len = t + XFADE + END_CARD - XFADE

    # Beats: shots joined by straight cuts, trimmed or gently slowed. Footage never repeats.
    used = set()
    scale = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p"
    for i, (beat, length) in enumerate(zip(film.beats, lengths), start=1):
        shots = beat["shots"]
        for s in shots:
            if s[0] in used:
                raise SystemExit(f"beat {i}: shot {s[0]} is already used in another beat")
            used.add(s[0])
        taken, factor = plan_shots(shots, length)
        if factor > MAX_SLOW:
            raise SystemExit(f"beat {i} needs {length:.1f}s but its shots give {sum(s[1] for s in shots):.1f}s: add a shot")
        inputs, parts = [], []
        for k, (shot, secs) in enumerate(zip(shots, taken)):
            name, zoom = shot[0], (shot[2] if len(shot) > 2 else 1.0)
            inputs += ["-t", f"{secs:.3f}", "-i", str(film.dir / "shots" / f"{name}.mp4")]
            crop = f"crop=iw/{zoom}:ih/{zoom}," if zoom != 1.0 else ""
            slow = f",setpts={factor:.4f}*PTS" if factor != 1.0 else ""
            parts.append(f"[{k}]{crop}{scale}{slow},fps={FPS}[s{k}]")
        joined = "".join(f"[s{k}]" for k in range(len(shots)))
        caption = ""
        if beat.get("place"):
            caption = (
                f",drawtext=fontfile='{FONT_I}':textfile='{film.text_file(f'place{i}', beat['place'])}':"
                f"fontsize=30:fontcolor=0xFAF4E6:box=1:boxcolor=0x231F1C@0.5:boxborderw=10:"
                f"x=56:y=h-84:alpha='if(lt(t,0.8),0,if(lt(t,1.6),(t-0.8)/0.8,if(lt(t,5.2),1,if(lt(t,6),(6-t)/0.8,0))))'"
            )
        graph = ";".join(parts) + f";{joined}concat=n={len(shots)}:v=1:a=0{caption}[v]"
        run(*inputs, "-filter_complex", graph, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "16",
            "-preset", "medium", "-t", f"{length:.3f}", str(film.tmp / f"beat{i}.mp4"))

    card = film.tmp / "endcard.mp4"
    subtitle = f"{film.cfg['name']} · {film.cfg['title']}"
    run(
        "-f", "lavfi", "-t", f"{END_CARD}", "-i", f"color=c=0x3B2416:s={W}x{H}:r={FPS}",
        "-vf",
        f"drawtext=fontfile='{FONT}':textfile='{film.text_file('t1', 'Legends of Spain')}':fontsize=72:fontcolor=0xF3E9D2:x=(w-tw)/2:y=h/2-90,"
        f"drawtext=fontfile='{FONT_I}':textfile='{film.text_file('t2', subtitle)}':fontsize=32:fontcolor=0xD9C29A:x=(w-tw)/2:y=h/2+10,"
        f"drawtext=fontfile='{FONT}':textfile='{film.text_file('t3', 'AI-generated historical dramatization · narration from sourced history')}':fontsize=22:fontcolor=0xB8954A:x=(w-tw)/2:y=h/2+90,"
        "fade=t=in:st=0:d=0.6,format=yuv420p",
        "-c:v", "libx264", "-crf", "16", str(card),
    )

    clips = [film.tmp / f"beat{i}.mp4" for i in range(1, len(film.beats) + 1)] + [card]
    all_lengths = lengths + [END_CARD]
    inputs, graph, prev, offset = [], [], "[0]", 0.0
    for c in clips:
        inputs += ["-i", str(c)]
    for i in range(1, len(clips)):
        offset += all_lengths[i - 1] - XFADE
        graph.append(f"{prev}[{i}]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}[x{i}]")
        prev = f"[x{i}]"
    disclosure = film.text_file("disclosure", "AI-generated historical dramatization")
    graph.append(
        f"{prev}drawtext=fontfile='{FONT}':textfile='{disclosure}':fontsize=26:fontcolor=0xFAF4E6:"
        f"box=1:boxcolor=0x231F1C@0.55:boxborderw=12:x=(w-tw)/2:y=48:enable='lt(t,3.5)',fade=t=in:st=0:d=0.8[v]"
    )
    silent = film.tmp / "picture.mp4"
    run(*inputs, "-filter_complex", ";".join(graph), "-map", "[v]", "-c:v", "libx264", "-crf", "17",
        "-preset", "slow", "-pix_fmt", "yuv420p", str(silent))

    audio_inputs, delays = [], []
    for n, ((path, _), start) in enumerate(zip(lines, starts)):
        audio_inputs += ["-i", str(path)]
        ms = int((start + LEAD) * 1000)
        delays.append(f"[{n}]adelay={ms}|{ms}[d{n}]")
    k = len(lines)
    mix = "".join(f"[d{n}]" for n in range(k))
    music = film.dir / "audio" / "music.mp3"
    graph = ";".join(delays) + (
        f";{mix}amix=inputs={k}:normalize=0,apad=whole_dur={film_len:.3f}[vo];"
        f"[vo]asplit[vo1][vo2];"
        f"[{k}]apad,atrim=0:{film_len:.3f},afade=t=in:d=1.5,afade=t=out:st={film_len - 3:.3f}:d=3,volume=0.55[m];"
        f"[m][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=30:release=600[duck];"
        f"[duck][vo2]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]"
    )
    mixed = film.tmp / "sound.wav"
    run(*audio_inputs, "-i", str(music), "-filter_complex", graph, "-map", "[a]", "-ar", "48000", str(mixed))

    master = film.out / f"{film.slug}-film-16x9.mp4"
    run("-i", str(silent), "-i", str(mixed), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(master))
    run("-i", str(master), "-vf", "crop=ih*9/16:ih,scale=720:1280,setsar=1", "-c:v", "libx264", "-crf", "19",
        "-c:a", "copy", "-movflags", "+faststart", str(film.out / f"{film.slug}-film-9x16.mp4"))

    cues = ["WEBVTT", ""]
    for n, ((_, d), start, beat) in enumerate(zip(lines, starts, film.beats), start=1):
        cues += [str(n), f"{ts(start + LEAD)} --> {ts(start + LEAD + d)}", beat["narration"], ""]
    (film.out / "video.en.vtt").write_text("\n".join(cues), encoding="utf-8", newline="\n")
    (film.out / "transcript.txt").write_text(" ".join(b["narration"] for b in film.beats) + "\n", encoding="utf-8")

    poster = film.cfg.get("poster", {"beat": len(film.beats) - 1})
    b = poster["beat"] - 1
    run("-ss", f"{starts[b] + lengths[b] * 0.6:.2f}", "-i", str(master), "-frames:v", "1", "-q:v", "2",
        str(film.out / "poster.jpg"))

    chapters = [f"{ts(s)[3:8]} {beat.get('place') or ''}".rstrip() for s, beat in zip(starts, film.beats)]
    print(json.dumps({
        "film_seconds": round(duration(master), 2),
        "beat_starts": [round(s, 2) for s in starts],
        "beat_lengths": [round(x, 2) for x in lengths],
        "chapters_hint": chapters,
    }, ensure_ascii=False, indent=1))


def cmd_check(film):
    master = film.out / f"{film.slug}-film-16x9.mp4"
    frames = film.tmp / "contact"
    frames.mkdir(exist_ok=True)
    for old in frames.glob("*.png"):
        old.unlink()
    run("-i", str(master), "-vf",
        "fps=0.4,scale=320:-1,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='%{pts\\:hms}':fontsize=18:fontcolor=yellow:x=6:y=6",
        str(frames / "f%02d.png"))
    run("-i", str(frames / "f%02d.png"), "-vf", "tile=6x7", "-frames:v", "1", str(film.out / "contact.jpg"))
    print(film.out / "contact.jpg")


def cmd_loops(film):
    """Seamless 6-second silent loops for story mode, plus the poster for the site."""
    media = ROOT / "public" / "media" / film.slug
    media.mkdir(parents=True, exist_ok=True)
    T = LOOP_SECONDS
    for loop in film.cfg.get("loops", []):
        name = f"loop-{loop['chapter']}"
        src = film.dir / "shots" / f"{loop['shot']}.mp4"
        graph = (
            f"[0]scale=960:540:force_original_aspect_ratio=increase,crop=960:540,fps=24,setsar=1,format=yuv420p,split[a][b];"
            f"[a]trim=1:{T},setpts=PTS-STARTPTS[main];[b]trim=0:1,setpts=PTS-STARTPTS[head];"
            f"[main][head]xfade=transition=fade:duration=1:offset={T - 2}[v]"
        )
        webm, mp4, jpg = (media / f"{name}.{ext}" for ext in ("webm", "mp4", "jpg"))
        run("-ss", str(loop.get("start", 0)), "-t", str(T), "-i", str(src), "-filter_complex", graph, "-map", "[v]",
            "-an", "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "40", "-row-mt", "1", "-deadline", "good", str(webm))
        run("-i", str(webm), "-an", "-c:v", "libx264", "-crf", "28", "-preset", "slow", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(mp4))
        run("-i", str(mp4), "-frames:v", "1", "-q:v", "4", str(jpg))
        sizes = ", ".join(f"{p.suffix[1:]} {p.stat().st_size / 1e6:.2f} MB" for p in (webm, mp4))
        print(f"{name}: {sizes}")
    vtt = film.out / "video.en.vtt"
    if vtt.exists():
        (media / "video.en.vtt").write_bytes(vtt.read_bytes())
    poster = film.out / "poster.jpg"
    if poster.exists():
        run("-i", str(poster), "-q:v", "3", str(ROOT / "src" / "assets" / "legends" / film.slug / "video-poster.jpg"))
        print("poster copied")


VW, VH = 720, 1280


def wrap(text, width=34):
    """Two lines for a caption too wide for a phone, broken at a " · " or the space nearest the middle."""
    if len(text) <= width:
        return text
    if " · " in text:
        parts = text.split(" · ")
        best = min(range(1, len(parts)), key=lambda k: abs(len(" · ".join(parts[:k])) - len(text) / 2))
        return " · ".join(parts[:best]) + "\n" + " · ".join(parts[best:])
    spaces = [k for k, c in enumerate(text) if c == " "]
    k = min(spaces, key=lambda k: abs(k - len(text) / 2))
    return text[:k] + "\n" + text[k + 1:]


def find_focus(src, at):
    """Horizontal centre (0-1) of the 9:16 window holding the most edge detail around `at` seconds."""
    w, h = 256, 144
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-ss", f"{at:.2f}", "-i", str(src), "-frames:v", "3", "-vf",
         f"scale={w}:{h},format=gray,edgedetect=low=0.08:high=0.25", "-f", "rawvideo", "-"],
        check=True, capture_output=True).stdout
    cols = [0.0] * w
    for f in range(len(raw) // (w * h)):
        base = f * w * h
        for y in range(h):
            row = raw[base + y * w: base + (y + 1) * w]
            weight = 1.4 if h * 0.2 < y < h * 0.8 else 1.0  # subjects sit mid-frame more than at the edges
            for x in range(w):
                cols[x] += row[x] * weight
    win = round(h * 9 / 16)
    best, best_x = -1.0, (w - win) // 2
    run_sum = sum(cols[:win])
    for x in range(0, w - win + 1):
        if x:
            run_sum += cols[x + win - 1] - cols[x - 1]
        centre = x + win / 2
        prior = 1 - 0.35 * abs(centre - w / 2) / (w / 2)  # a gentle pull towards the middle
        if run_sum * prior > best:
            best, best_x = run_sum * prior, x
    return round((best_x + win / 2) / w, 3)


def cmd_vertical(film):
    lines = film.narration()
    lengths = film.beat_lengths(lines)
    starts, t = [], 0.0
    for length in lengths:
        starts.append(t)
        t += length - XFADE
    media = ROOT / "public" / "media" / film.slug
    media.mkdir(parents=True, exist_ok=True)
    report = []
    for i, (beat, length) in enumerate(zip(film.beats, lengths), start=1):
        shots = beat["shots"]
        taken, factor = plan_shots(shots, length)
        inputs, parts = [], []
        for k, (shot, secs) in enumerate(zip(shots, taken)):
            name, zoom = shot[0], (shot[2] if len(shot) > 2 else 1.0)
            src = film.dir / "shots" / f"{name}.mp4"
            inputs += ["-t", f"{secs:.3f}", "-i", str(src)]
            crop = f"crop=iw/{zoom}:ih/{zoom}," if zoom != 1.0 else ""
            slow = f",setpts={factor:.4f}*PTS" if factor != 1.0 else ""
            focus = shot[3] if len(shot) > 3 else find_focus(src, min(secs, duration(src)) / 2)
            report.append(f"beat {i} shot {name}: {focus}")
            if focus == "fit":
                parts.append(
                    f"[{k}]{crop}fps={FPS},setsar=1,split[f{k}a][f{k}b];"
                    f"[f{k}a]scale=-2:{VH},crop={VW}:{VH},boxblur=28:2,eq=brightness=-0.14[bg{k}];"
                    f"[f{k}b]scale={VW}:-2[fg{k}];[bg{k}][fg{k}]overlay=0:(H-h)/2-80,format=yuv420p{slow}[s{k}]")
            else:
                parts.append(
                    f"[{k}]{crop}scale=-2:{VH},crop={VW}:{VH}:x='min(max(iw*{focus}-{VW}/2,0),iw-{VW})':y=0,"
                    f"fps={FPS},setsar=1,format=yuv420p{slow}[s{k}]")
        joined = "".join(f"[s{k}]" for k in range(len(shots)))
        caption = ""
        if beat.get("place"):
            caption = (
                f",drawtext=fontfile='{FONT_I}':textfile='{film.text_file(f'vplace{i}', wrap(beat['place']))}':"
                f"text_align=C:line_spacing=8:"
                f"fontsize=30:fontcolor=0xFAF4E6:box=1:boxcolor=0x231F1C@0.5:boxborderw=10:"
                f"x=(w-tw)/2:y=210:alpha='if(lt(t,0.8),0,if(lt(t,1.6),(t-0.8)/0.8,if(lt(t,5.2),1,if(lt(t,6),(6-t)/0.8,0))))'"
            )
        graph = ";".join(parts) + f";{joined}concat=n={len(shots)}:v=1:a=0,fps={FPS}{caption}[v]"
        run(*inputs, "-filter_complex", graph, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "16",
            "-preset", "medium", "-t", f"{length:.3f}", str(film.tmp / f"vbeat{i}.mp4"))

    card = film.tmp / "vendcard.mp4"
    lines_card = [
        ("Legends of Spain", FONT, 64, "0xF3E9D2", -150),
        (film.cfg["name"], FONT_I, 34, "0xD9C29A", -40),
        (film.cfg["title"], FONT_I, 34, "0xD9C29A", 10),
        ("AI-generated historical dramatization", FONT, 24, "0xB8954A", 110),
        ("narration from sourced history", FONT, 24, "0xB8954A", 145),
    ]
    draw = ",".join(
        f"drawtext=fontfile='{font}':textfile='{film.text_file(f'vc{n}', text)}':fontsize={size}:"
        f"fontcolor={color}:x=(w-tw)/2:y=h/2{dy:+d}"
        for n, (text, font, size, color, dy) in enumerate(lines_card))
    run("-f", "lavfi", "-t", f"{END_CARD}", "-i", f"color=c=0x3B2416:s={VW}x{VH}:r={FPS}",
        "-vf", f"{draw},fade=t=in:st=0:d=0.6,format=yuv420p", "-c:v", "libx264", "-crf", "16", str(card))

    clips = [film.tmp / f"vbeat{i}.mp4" for i in range(1, len(film.beats) + 1)] + [card]
    all_lengths = lengths + [END_CARD]
    inputs, graph, prev, offset = [], [], "[0]", 0.0
    for c in clips:
        inputs += ["-i", str(c)]
    for i in range(1, len(clips)):
        offset += all_lengths[i - 1] - XFADE
        graph.append(f"{prev}[{i}]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}[x{i}]")
        prev = f"[x{i}]"
    disclosure = film.text_file("vdisclosure", "AI-generated historical dramatization")
    graph.append(
        f"{prev}drawtext=fontfile='{FONT}':textfile='{disclosure}':fontsize=28:fontcolor=0xFAF4E6:"
        f"box=1:boxcolor=0x231F1C@0.55:boxborderw=12:x=(w-tw)/2:y=150:enable='lt(t,3.5)',fade=t=in:st=0:d=0.8[v]")
    master = film.out / f"{film.slug}-film-16x9.mp4"
    out = media / "film-9x16.mp4"
    run(*inputs, "-i", str(master), "-filter_complex", ";".join(graph), "-map", "[v]", "-map", f"{len(clips)}:a",
        "-c:v", "libx264", "-preset", "slow", "-crf", "31", "-maxrate", "1200k", "-bufsize", "2400k",
        "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "96k", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(out))
    poster = film.cfg.get("poster", {"beat": len(film.beats) - 1})
    b = poster["beat"] - 1
    run("-ss", f"{starts[b] + lengths[b] * 0.6:.2f}", "-i", str(out), "-frames:v", "1", "-vf", "scale=540:-2",
        "-q:v", "5", str(media / "film-9x16.jpg"))
    run("-i", str(out), "-vf", "fps=1/3,scale=144:-2,tile=10x3", "-frames:v", "1", str(film.out / "vertical-contact.jpg"))
    print("\n".join(report))
    print(f"{out.relative_to(ROOT)}: {out.stat().st_size / 1e6:.1f} MB, {duration(out):.1f} s")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in {"plan", "build", "check", "loops", "vertical"}:
        print(__doc__)
        sys.exit(2)
    {"plan": cmd_plan, "build": cmd_build, "check": cmd_check, "loops": cmd_loops, "vertical": cmd_vertical}[sys.argv[1]](Film(sys.argv[2]))
