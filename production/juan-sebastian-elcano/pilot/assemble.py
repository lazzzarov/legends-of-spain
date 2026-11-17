"""Assemble the Elcano pilot film from the generated shots, narration and music.

Run from this folder: python assemble.py
Needs ffmpeg/ffprobe on PATH. Writes everything to out/.
"""
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
TMP = OUT / "tmp"
OUT.mkdir(exist_ok=True)
TMP.mkdir(exist_ok=True)

W, H, FPS = 1280, 720, 24
FONT = "C\\:/Windows/Fonts/georgia.ttf"
FONT_I = "C\\:/Windows/Fonts/georgiai.ttf"
VO_TEMPO = 1.06  # a touch quicker than the voice's natural pace
LEAD, TAIL = 0.5, 0.7  # silence before and after each line inside its beat
XFADE = 0.6  # dissolve between beats
END_CARD = 4.0

# Beat: shots in order as (file in shots/, usable seconds[, zoom to crop the edges]), on-screen place/date, narration
# (from video-script.md). A beat longer than one shot cuts to a second, different shot; it never
# repeats footage. A beat a little longer than its shots plays them slightly slower (at most 1.4x).
BEATS = [
    ([("1", 6.0)], "", "In 1521, an expedition sent west to reach the Spice Islands was falling apart."),
    ([("2", 9.0), ("21", 7.0)], "Mactan · April 1521", "Its commander, Ferdinand Magellan, had been killed on Mactan. After a run of command changes, a ship's master named Juan Sebastián Elcano was captain of the Victoria."),
    ([("3", 8.0), ("31", 10.0)], "Tidore, Moluccas · December 1521", "At Tidore the other ship was leaking. The Victoria would go home alone: west, by the Portuguese route, without calling at any port. Sixty men went aboard."),
    ([("4", 9.0), ("41", 7.0)], "Cape of Good Hope · 1522", "For about nine weeks, gales held her off the Cape of Good Hope. Scurvy spread and the ship leaked. The crew begged him to put in at Mozambique. He refused."),
    ([("5", 10.0)], "Cape Verde · July 1522", "Starving, they stopped at Portuguese Cape Verde, and found their calendar a day behind. When the Portuguese seized the boat's crew, Elcano cut the cable and left them."),
    ([("6-seedance", 9.0)], "Sanlúcar de Barrameda · 6 September 1522", "On 6 September 1522 the Victoria reached Sanlúcar. Eighteen men came home."),
    ([("7", 8.0, 1.06)], "", "Magellan planned the voyage and died on it. Elcano finished it. They had sailed right round the world."),
]
MAX_SLOW = 1.4


def run(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True)


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        check=True, capture_output=True, text=True,
    ).stdout
    return float(json.loads(out)["format"]["duration"])


def text_file(name, text):
    path = TMP / f"{name}.txt"
    path.write_text(text, encoding="utf-8")
    return str(path).replace("\\", "/").replace(":", "\\:")


def ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


# 1. Narration: tempo-adjust each line and measure it; each beat is as long as its line needs.
lines = []
for i, beat in enumerate(BEATS, start=1):
    src = HERE / "audio" / f"vo{i}.wav"
    dst = TMP / f"vo{i}.wav"
    run("-i", str(src), "-filter:a", f"atempo={VO_TEMPO},aresample=48000", "-ac", "2", str(dst))
    lines.append((dst, duration(dst)))

beat_lengths = [max(LEAD + d + TAIL, 5.0) for _, d in lines]
# Each beat after the first overlaps the previous one by XFADE.
starts, t = [], 0.0
for length in beat_lengths:
    starts.append(t)
    t += length - XFADE
film_len = t + XFADE + END_CARD - XFADE

# 2. Video for each beat: its shots joined by a straight cut, trimmed or gently slowed to fit.
def plan_shots(shots, length):
    """Seconds of footage to take from each shot, and the slow-down factor."""
    available = sum(shot[1] for shot in shots)
    if available >= length:
        # Keep the first shots whole; the last one absorbs the difference.
        taken = [shot[1] for shot in shots[:-1]]
        taken.append(length - sum(taken))
        if taken[-1] < 2.0:  # too short to read as a shot: share the time instead
            taken = [shot[1] * length / available for shot in shots]
        return taken, 1.0
    factor = length / available
    if factor > MAX_SLOW:
        raise SystemExit(f"beat needs {length:.1f}s but its shots give {available:.1f}s: add a shot")
    return [shot[1] for shot in shots], factor


scale = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p"
for i, ((shots, place, _), length) in enumerate(zip(BEATS, beat_lengths), start=1):
    taken, factor = plan_shots(shots, length)
    inputs, parts = [], []
    for k, (shot, secs) in enumerate(zip(shots, taken)):
        name, zoom = shot[0], (shot[2] if len(shot) > 2 else 1.0)
        inputs += ["-t", f"{secs:.3f}", "-i", str(HERE / "shots" / f"{name}.mp4")]
        crop = f"crop=iw/{zoom}:ih/{zoom}," if zoom != 1.0 else ""
        slow = f",setpts={factor:.4f}*PTS" if factor != 1.0 else ""
        parts.append(f"[{k}]{crop}{scale}{slow},fps={FPS}[s{k}]")
    joined = "".join(f"[s{k}]" for k in range(len(shots)))
    caption = ""
    if place:
        caption = (
            f",drawtext=fontfile='{FONT_I}':textfile='{text_file(f'place{i}', place)}':"
            f"fontsize=30:fontcolor=0xFAF4E6:box=1:boxcolor=0x231F1C@0.5:boxborderw=10:"
            f"x=56:y=h-84:alpha='if(lt(t,0.8),0,if(lt(t,1.6),(t-0.8)/0.8,if(lt(t,5.2),1,if(lt(t,6),(6-t)/0.8,0))))'"
        )
    graph = ";".join(parts) + f";{joined}concat=n={len(shots)}:v=1:a=0{caption}[v]"
    run(*inputs, "-filter_complex", graph, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "16",
        "-preset", "medium", "-t", f"{length:.3f}", str(TMP / f"beat{i}.mp4"))

# 3. End card: title and disclosure on the parchment colour.
card = TMP / "endcard.mp4"
run(
    "-f", "lavfi", "-t", f"{END_CARD}", "-i", f"color=c=0x3B2416:s={W}x{H}:r={FPS}",
    "-vf",
    f"drawtext=fontfile='{FONT}':textfile='{text_file('t1', 'Legends of Spain')}':fontsize=72:fontcolor=0xF3E9D2:x=(w-tw)/2:y=h/2-90,"
    f"drawtext=fontfile='{FONT_I}':textfile='{text_file('t2', 'Juan Sebastián Elcano · The Long Way Home')}':fontsize=32:fontcolor=0xD9C29A:x=(w-tw)/2:y=h/2+10,"
    f"drawtext=fontfile='{FONT}':textfile='{text_file('t3', 'AI-generated historical dramatization · narration from sourced history')}':fontsize=22:fontcolor=0xB8954A:x=(w-tw)/2:y=h/2+90,"
    "fade=t=in:st=0:d=0.6,format=yuv420p",
    "-c:v", "libx264", "-crf", "16", str(card),
)

# 4. Join the beats with dissolves, then add the opening disclosure.
clips = [TMP / f"beat{i}.mp4" for i in range(1, len(BEATS) + 1)] + [card]
lengths = beat_lengths + [END_CARD]
inputs, graph, prev, offset = [], [], "[0]", 0.0
for c in clips:
    inputs += ["-i", str(c)]
for i in range(1, len(clips)):
    offset += lengths[i - 1] - XFADE
    graph.append(f"{prev}[{i}]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}[x{i}]")
    prev = f"[x{i}]"
disclosure = text_file("disclosure", "AI-generated historical dramatization")
graph.append(
    f"{prev}drawtext=fontfile='{FONT}':textfile='{disclosure}':fontsize=26:fontcolor=0xFAF4E6:"
    f"box=1:boxcolor=0x231F1C@0.55:boxborderw=12:x=(w-tw)/2:y=48:enable='lt(t,3.5)',fade=t=in:st=0:d=0.8[v]"
)
silent = TMP / "picture.mp4"
run(*inputs, "-filter_complex", ";".join(graph), "-map", "[v]", "-c:v", "libx264", "-crf", "17",
    "-preset", "slow", "-pix_fmt", "yuv420p", str(silent))

# 5. Sound: each line at its beat's start; music underneath, ducked under the voice.
audio_inputs, delays = [], []
for n, ((path, _), start) in enumerate(zip(lines, starts)):
    audio_inputs += ["-i", str(path)]
    ms = int((start + LEAD) * 1000)
    delays.append(f"[{n}]adelay={ms}|{ms}[d{n}]")
k = len(lines)
mix = "".join(f"[d{n}]" for n in range(k))
music = str(HERE / "audio" / "music.mp3")
graph = ";".join(delays) + (
    f";{mix}amix=inputs={k}:normalize=0,apad=whole_dur={film_len:.3f}[vo];"
    f"[vo]asplit[vo1][vo2];"
    f"[{k}]atrim=0:{film_len:.3f},afade=t=in:d=1.5,afade=t=out:st={film_len - 3:.3f}:d=3,volume=0.55[m];"
    f"[m][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=30:release=600[duck];"
    f"[duck][vo2]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]"
)
mixed = TMP / "sound.wav"
run(*audio_inputs, "-i", music, "-filter_complex", graph, "-map", "[a]", "-ar", "48000", str(mixed))

master = OUT / "elcano-film-16x9.mp4"
run("-i", str(silent), "-i", str(mixed), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(master))

# 6. Vertical cut for social: centre crop.
run("-i", str(master), "-vf", "crop=ih*9/16:ih,scale=720:1280,setsar=1", "-c:v", "libx264", "-crf", "19",
    "-c:a", "copy", "-movflags", "+faststart", str(OUT / "elcano-film-9x16.mp4"))

# 7. Captions and transcript from the same timings.
cues = ["WEBVTT", ""]
for n, ((_, d), start, beat) in enumerate(zip(lines, starts, BEATS), start=1):
    cues += [str(n), f"{ts(start + LEAD)} --> {ts(start + LEAD + d)}", beat[2], ""]
(OUT / "video.en.vtt").write_text("\n".join(cues), encoding="utf-8")
(OUT / "transcript.txt").write_text(" ".join(b[2] for b in BEATS) + "\n", encoding="utf-8")

# 8. Poster frame: the arrival at Sanlúcar.
run("-ss", f"{starts[5] + beat_lengths[5] - 2:.2f}", "-i", str(master), "-frames:v", "1", "-q:v", "2",
    str(OUT / "poster.jpg"))

print(json.dumps({
    "film_seconds": round(duration(master), 2),
    "beats": [round(x, 2) for x in beat_lengths],
    "starts": [round(x, 2) for x in starts],
}))
