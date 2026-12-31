#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy>=2", "sounddevice>=0.5", "soundfile>=0.13", "soxr>=1.0"]
# ///
"""Play a song and pulse a light to its beat: bright on each beat, then dimming until the next.

    uv run scripts/beat.py song.mp3 "#a064ff"

It needs the REST API running (`lightcontrol serve`). Ctrl+C stops early. Either way the light then goes back to how
it was. With --no-light it only plays the song, and needs no API.

The API itself uses `--analyse` and `--clock`, which leave lights alone too, for timed shows.
"""

from __future__ import annotations

import argparse
import http.client
import json
import math
import signal
import statistics
import sys
import threading
import time
import urllib.parse
from collections import deque
from collections.abc import Callable, Iterable, Sequence
from functools import partial
from itertools import pairwise
from pathlib import Path
from typing import Any

# More than three flashes a second can trigger seizures in people with photosensitive epilepsy.
SAFE_GAP = 1 / 3
FASTEST_GAP = 0.25  # any closer and the light has no time to dim between flashes
KEEP_ALIVE = 2.0  # the light disconnects after about three idle seconds, and takes two more to reconnect
LATE = 0.1  # a flash later than this looks off the beat, so skip it
DETECTED_LATE = 0.03  # `track` places drum hits about this long after they start
FIRST_TRIP = 0.12  # seconds a command is expected to take, until some have been timed

# How finding the beat looks at a song: in overlapping windows of samples, each a frame later than the one before.
RATE = 22050  # samples a second, plenty for hearing drums
WINDOW = 2048
HOP = 512
FRAME_RATE = RATE / HOP
BANDS = 128  # of pitch
TEMPO_FRAMES = int(8 * FRAME_RATE)  # the tempo is judged from eight seconds at a time
TELL_EVERY = 0.25  # seconds between saying where the song is
PEAK_RATE = 100  # loudnesses a second in an analysis, for drawing the song
CHUNK = 128  # frames to work on at once, few enough to stay in a small processor's cache

type Request = tuple[str, dict[str, Any] | None]  # a path below /lights/{light}, and a body


class Problem(Exception):
    """Something to tell the user, without a traceback."""


# Deciding what the light should do


def thin(beats: Sequence[float], min_gap: float = SAFE_GAP) -> list[float]:
    """Leave out beats so that none are closer than `min_gap`. Fast songs pulse on every other beat, say."""
    if len(beats) < 2:
        return list(beats)
    usual = statistics.median(b - a for a, b in pairwise(beats))
    # The margin keeps small variations from dropping single beats out of a steady rhythm.
    step = max(1, math.ceil(min_gap * 1.08 / usual))
    kept: list[float] = []
    for beat in beats[::step]:
        if not kept or beat - kept[-1] >= min_gap:
            kept.append(beat)
    return kept


def fade(since: float, gap: float, bright: int, dim: int) -> int:
    """The brightness some seconds after a beat, when the next beat comes `gap` seconds after it."""
    length = min(gap * 0.75, 1.0)
    left = max(0.0, 1 - since / length)
    return round(dim + (bright - dim) * left**2)


def pulse(
    beats: Sequence[float],
    *,
    bright: int,
    dim: int,
    delay: float,
    min_gap: float = SAFE_GAP,
    position: Callable[[], float],
    playing: Callable[[], bool],
    send: Callable[[int], None],
    sleep: Callable[[float], None] = time.sleep,
) -> None:
    """Send brightnesses while the song plays. `position` is how many seconds of it have been heard."""
    trips = deque([FIRST_TRIP], maxlen=15)
    coming = 0  # index of the next beat
    flashed = -math.inf
    shown: int | None = None
    sent = -math.inf
    warned = False
    while playing():
        trip = statistics.median(trips)
        # The light changes about halfway through a command, the rest being its reply. So think ahead by that much:
        # `now` is where the song will be when something sent at this moment shows.
        now = position() + trip / 2 - delay
        while coming < len(beats) and (beats[coming] < now - LATE or beats[coming] - flashed < min_gap * 0.99):
            coming += 1
        wait = beats[coming] - now if coming < len(beats) else math.inf
        if wait <= trip * 1.25:  # another fade step might make the beat late
            sleep(max(0.0, wait))
            level = bright
            flashed = max(now, beats[coming])
            coming += 1
        else:
            gap = beats[coming] - flashed if coming < len(beats) else math.inf
            # The last step before a beat goes all the way down, however few steps there was time for.
            level = dim if wait < trip * 2.6 else fade(now - flashed, gap, bright, dim)
            if level == shown and position() - sent < KEEP_ALIVE:
                sleep(0.01)
                continue
        started = position()
        try:
            send(level)
        except Problem as err:
            if not warned:
                print(f"The light missed a command, still trying: {err}", file=sys.stderr)
                warned = True
            shown = None
            sleep(0.5)
            continue
        shown, sent = level, position()
        trips.append(sent - started)


def undo(before: dict[str, Any], *, recolored: bool) -> list[Request]:
    """The requests that put a light back to an earlier state."""
    requests: list[Request] = []
    change = {} if before["brightness"] is None else {"brightness": before["brightness"]}
    if recolored:
        if before["mode"] == "pattern":
            speed = {"speed": before["painting"]["speed"]} if before["painting"] else {}  # layered ones have none
            requests.append(("/pattern", {"name": before["effect"], **speed}))
        elif before["mode"] == "painting":
            requests.append(("/paint", before["painting"]))
        elif before["mode"] in ("scene", "music", "video"):
            if before["effect"] is not None:
                change[before["mode"]] = before["effect"]
        elif before["color"] is not None:
            change["color"] = before["color"]
        elif before["kelvin"] is not None:
            change["kelvin"] = before["kelvin"]
        else:
            # The whole light goes white first, as many lights cannot set the white of a segment.
            white = next((segment["kelvin"] for segment in before["segments"] if segment["kelvin"] is not None), None)
            if white is not None:
                change["kelvin"] = white
            groups: dict[tuple[str, Any], list[int]] = {}
            for number, segment in enumerate(before["segments"], start=1):
                for kind in ("color", "kelvin"):
                    if segment[kind] is not None and (kind, segment[kind]) != ("kelvin", white):
                        groups.setdefault((kind, segment[kind]), []).append(number)
            requests += [("/segments", {"segments": numbers, kind: value}) for (kind, value), numbers in groups.items()]
    if change:
        requests.insert(0, ("", change))
    if before["on"] is False:
        requests.append(("/off", None))
    return requests


# Talking to the API


class Api:
    def __init__(self, url: str) -> None:
        parts = urllib.parse.urlsplit(url)
        if parts.scheme != "http" or not parts.hostname:
            raise Problem(f"{url!r} is not an address like http://127.0.0.1:8000")
        self._url = url
        self._http = http.client.HTTPConnection(parts.hostname, parts.port or 80, timeout=60)

    def request(self, method: str, path: str, body: dict[str, Any] | None = None) -> Any:
        """Reuses one connection, which is quicker. The API closes it when idle, so that is worth a second try."""
        try:
            try:
                return self._request(method, path, body)
            except (http.client.RemoteDisconnected, ConnectionResetError, BrokenPipeError):
                return self._request(method, path, body)
        except (OSError, http.client.HTTPException) as err:
            raise Problem(f"no answer from {self._url} ({err}). Is `lightcontrol serve` running?") from err

    def _request(self, method: str, path: str, body: dict[str, Any] | None) -> Any:
        try:
            headers = {} if body is None else {"Content-Type": "application/json"}
            self._http.request(method, path, None if body is None else json.dumps(body), headers)
            reply = self._http.getresponse()
            text = reply.read()
        except BaseException:  # including Ctrl+C, which would leave half a reply in the way of the next request
            self._http.close()
            raise
        try:
            content = json.loads(text)
        except ValueError:
            content = text.decode(errors="replace")
        if reply.status >= 400:
            raise Problem(content.get("detail", content) if isinstance(content, dict) else content)
        return content


def only_light(api: Api) -> str:
    print("Looking for lights...")
    lights = api.request("GET", "/lights")
    if not lights:
        raise Problem("no lights found nearby")
    if len(lights) > 1:
        listed = "\n".join(f"  --light {each['name']}" for each in lights)
        raise Problem(f"there are several lights nearby; add one of these:\n{listed}")
    return lights[0]["address"]


# Sound. The imports are slow, so they wait until the arguments are known to be good.


def check_sound() -> None:
    """Finding the beat takes a while, so learn first whether the song can be played at all."""
    try:
        import sounddevice  # noqa: F401
    except OSError as err:  # on Linux it does not bring PortAudio along
        raise Problem("playing sound needs PortAudio. On Raspberry Pi OS: sudo apt install libportaudio2") from err


def load(path: Path) -> tuple[Any, int]:
    """The song's samples, as frames by channels, and its sample rate."""
    import soundfile

    try:
        samples, rate = soundfile.read(path, dtype="float32", always_2d=True)
    except (OSError, soundfile.SoundFileError) as err:
        raise Problem(f"cannot read {path}: {err}") from err
    if not len(samples):
        raise Problem(f"{path} has no sound in it")
    return samples, rate


def find_beats(samples: Any, rate: int) -> list[float]:
    """When each beat falls, in seconds."""
    import numpy as np
    import soxr

    mono = samples @ np.full(samples.shape[1], 1 / samples.shape[1], np.float32)
    strength = onsets(soxr.resample(mono, rate, RATE))
    if not strength.any():
        return []
    return [max(0.0, float(frame) / FRAME_RATE - DETECTED_LATE) for frame in track(strength, beat_length(strength))]


def analyse(samples: Any, rate: int) -> dict[str, Any]:
    """What an editor needs to draw a song: its length and beats in seconds, and how loud it is, from 0 to 100."""
    import numpy as np

    starts = np.arange(0, len(samples), rate / PEAK_RATE).astype(int)
    peaks = np.maximum.reduceat(np.abs(samples).max(axis=1), starts)
    return {
        "duration": len(samples) / rate,
        "beats": [round(beat, 3) for beat in find_beats(samples, rate)],
        "peaks": np.round(peaks / max(float(peaks.max()), 1e-9) * 100).astype(int).tolist(),
    }


# Finding the beat. This does what librosa's `beat_track` does, which follows Ellis, "Beat Tracking by Dynamic
# Programming" (2007). librosa itself compiles code each time it starts, which takes a Raspberry Pi far longer than the
# work does.


def mel_filters() -> Any:
    """How much each frequency of a window counts towards each band, as frequencies by bands."""
    import numpy as np

    # Bands are evenly spaced up to 1000 Hz, and from there each is a fixed ratio above the last.
    step, corner, ratio = 200 / 3, 15.0, math.log(6.4) / 27
    top = corner + math.log(RATE / 2 / 1000) / ratio
    mels = np.linspace(0, top, BANDS + 2)
    edges = np.where(mels < corner, mels * step, 1000 * np.exp((mels - corner) * ratio))
    low, middle, high = edges[:-2], edges[1:-1], edges[2:]
    pitches = np.fft.rfftfreq(WINDOW, 1 / RATE)[:, None]
    triangles = np.minimum((pitches - low) / (middle - low), (high - pitches) / (high - middle))
    return (np.maximum(0, triangles) * 2 / (high - low)).astype(np.float32)


def hann(length: int) -> Any:
    """A window's shape, which fades it in and out."""
    import numpy as np

    return np.hanning(length + 1)[:-1].astype(np.float32)


def onsets(mono: Any) -> Any:
    """How strongly sounds start in each frame: the median, over the bands, of how much louder each one got."""
    import numpy as np

    windows = np.lib.stride_tricks.sliding_window_view(np.pad(mono, WINDOW // 2), WINDOW)[::HOP]
    shape, filters = hann(WINDOW), mel_filters()
    loudness = np.empty((len(windows), BANDS), np.float32)
    for at in range(0, len(windows), CHUNK):
        spectrum = np.fft.rfft(windows[at : at + CHUNK] * shape)
        loudness[at : at + CHUNK] = (spectrum.real**2 + spectrum.imag**2) @ filters
    loudness = 10 * np.log10(np.maximum(loudness, 1e-10))
    np.maximum(loudness, loudness.max() - 80, out=loudness)
    rises = np.median(np.maximum(0, np.diff(loudness, axis=0)), axis=1)
    # A window hears a sound before it is centred on it, so move them later by half a window.
    return np.pad(rises, (1 + WINDOW // 2 // HOP, 0))[: len(windows)]


def beat_length(strength: Any) -> int:
    """How many frames there usually are from one beat to the next."""
    import numpy as np

    padded = np.pad(strength, TEMPO_FRAMES // 2, mode="linear_ramp")
    windows = np.lib.stride_tricks.sliding_window_view(padded, TEMPO_FRAMES)[: len(strength)]
    shape = hann(TEMPO_FRAMES)
    size = 720  # at least twice the window, so that its end does not meet its start, and quick to transform
    power = np.zeros(size // 2 + 1)
    for at in range(0, len(windows), CHUNK):
        chunk = windows[at : at + CHUNK] * shape
        energy = np.square(chunk).sum(axis=1, keepdims=True)
        spectrum = np.fft.rfft(chunk, size)
        # Loud stretches count no more than quiet ones.
        power += ((spectrum.real**2 + spectrum.imag**2) / np.where(energy > 0, energy, 1)).sum(axis=0)
    # How alike the song is to itself, this many frames later.
    alike = np.fft.irfft(power / len(windows), size)[1:TEMPO_FRAMES]
    tempos = 60 * FRAME_RATE / np.arange(1, TEMPO_FRAMES)
    score = np.log1p(1e6 * np.maximum(0, alike)) - 0.5 * np.log2(tempos / 120) ** 2  # tempos near 120 are likelier
    score[tempos >= 320] = -np.inf
    return int(np.argmax(score)) + 1


def track(strength: Any, length: int) -> Any:
    """The frames of the beats: the path through the song that best meets strong onsets while keeping an even pace."""
    import numpy as np

    near = np.exp(-0.5 * (np.arange(-length, length + 1) * 32 / length) ** 2)
    score = np.convolve(strength / strength.std(ddof=1), near)[length:-length]

    # The best total for a path that ends in each frame, and the beat before it on that path. A beat follows the last by
    # half to two lengths, so half a length of frames at a time depend only on totals that are already known.
    gaps = np.arange(round(length / 2), 2 * length + 1)
    uneven = 100 * np.log(gaps / length) ** 2
    start = 2 * length  # totals begin here, after enough impossible ones for the first frames to look back on
    totals = np.full(start + len(score), -np.inf)
    previous = np.empty(len(score), int)
    for at in range(0, len(score), int(gaps[0])):
        frames = np.arange(at, min(at + int(gaps[0]), len(score)))
        choices = totals[start + frames[:, None] - gaps] - uneven
        best = choices.argmax(axis=1)
        total = choices[np.arange(len(frames)), best]
        found = total > -np.inf
        totals[start + frames] = score[frames] + np.where(found, total, 0)
        previous[frames] = np.where(found, frames - gaps[best], -1)
    totals = totals[start:]
    previous[: np.argmax(score >= 0.01 * score.max())] = -1  # nothing comes before the first sound

    # Go back from the last peak that is not far below the others.
    peaks = np.flatnonzero((totals > np.append(np.inf, totals[:-1])) & (totals >= np.append(totals[1:], -np.inf)))
    good = peaks[totals[peaks] >= 0.5 * np.median(totals[peaks])] if len(peaks) else peaks
    path = [int(good[-1]) if len(good) else len(totals) - 1]
    while previous[path[-1]] >= 0:
        path.append(int(previous[path[-1]]))
    beats = np.array(path[::-1])

    # Leave out beats in the quiet before the song starts and after it ends.
    usual = np.convolve(score[beats], np.hanning(5), "same")
    loud = np.flatnonzero(score > 0.5 * np.sqrt(np.mean(usual**2)))
    return beats[(beats >= loud[0]) & (beats <= loud[-1])] if len(loud) else beats[:0]


def gain(volume: int) -> float:
    """What to multiply samples by. Squared, as ears would hear most of a plain one's change near the quiet end."""
    return (volume / 100) ** 2


class Player:
    """Plays samples and knows which moment is being heard, however long the speakers' buffer is."""

    def __init__(self, samples: Any, rate: int, volume: int = 100) -> None:
        import numpy
        import sounddevice

        self.volume = volume  # in percent; can be changed while playing
        self._gain = gain(volume)  # what the last samples were played at
        self._ramp = numpy.linspace
        self._stop = sounddevice.CallbackStop
        self._samples, self._rate, self._next = samples, rate, 0
        self._heard: tuple[float, int] | None = None  # a time on the stream's clock, and the frame heard then
        try:
            self._stream = sounddevice.OutputStream(
                samplerate=rate, channels=samples.shape[1], dtype="float32", latency="high", callback=self._fill
            )
        except sounddevice.PortAudioError as err:
            raise Problem(f"cannot play sound: {err}") from err

    def _fill(self, out: Any, frames: int, times: Any, _status: Any) -> None:
        chunk = self._samples[self._next : self._next + frames]
        before, self._gain = self._gain, gain(self.volume)
        # Move to a new volume gradually, as a sudden step clicks.
        out[: len(chunk)] = chunk * self._ramp(before, self._gain, len(chunk), dtype="float32")[:, None]
        out[len(chunk) :] = 0
        self._heard = (times.outputBufferDacTime, self._next)
        self._next += frames
        if len(chunk) < frames:
            raise self._stop

    def __enter__(self) -> Player:
        self._stream.start()
        return self

    def __exit__(self, *_: object) -> None:
        self._stream.close()

    def started(self) -> bool:
        return self._heard is not None

    def position(self) -> float:
        if self._heard is None:
            return 0.0
        when, frame = self._heard
        return frame / self._rate + self._stream.time - when

    def playing(self) -> bool:
        return self._stream.active


def tell_time(player: Player, sleep: Callable[[float], None] = time.sleep) -> None:
    """Print which moment of the song is being heard, in seconds, until it ends."""
    while player.playing():
        if player.started():
            print(f"At {player.position():.3f}", flush=True)
            sleep(TELL_EVERY)
        else:
            sleep(0.01)


def follow_volume(player: Player, lines: Iterable[bytes]) -> None:
    """Set the volume to each line as it comes."""
    for line in lines:
        player.volume = int(line)


def percent(text: str, lowest: int = 1) -> int:
    if not text.isdecimal() or not lowest <= int(text) <= 100:
        raise argparse.ArgumentTypeError(f"must be a whole number from {lowest} to 100")
    return int(text)


def arguments(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Play a song and pulse a light to its beat.")
    parser.add_argument("song", type=Path, help="an MP3, WAV, FLAC or OGG file")
    parser.add_argument("color", nargs="?", help='such as "#a064ff" or orange; the light keeps its own if left out')
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--light", help="address, Bluetooth name or model; not needed if only one is nearby")
    which.add_argument("--no-light", action="store_true", help="only play the song, and leave every light alone")
    parser.add_argument("--bright", type=percent, default=100, help="brightness on the beat (default 100)")
    parser.add_argument("--dim", type=percent, default=10, help="brightness between beats (default 10)")
    parser.add_argument(
        "--delay", type=int, default=0, metavar="MS", help="show the light this much later, or earlier if negative"
    )
    parser.add_argument(
        "--volume", type=partial(percent, lowest=0), default=100, help="how loud the song is, from 0 (default 100)"
    )
    parser.add_argument(
        "--volume-from-stdin",
        action="store_true",
        help="also change the volume while playing, to each number written to standard input on a line of its own",
    )
    parser.add_argument(
        "--no-flash-limit",
        action="store_true",
        help="allow more than three flashes a second, which can trigger seizures in some people",
    )
    alone = parser.add_mutually_exclusive_group()
    alone.add_argument(
        "--analyse", action="store_true", help="only print the song's length, beats and loudness, as JSON"
    )
    alone.add_argument(
        "--clock", action="store_true", help="only play the song, printing where it is several times a second"
    )
    parser.add_argument("--url", default="http://127.0.0.1:8000", help="where the API is (default %(default)s)")
    args = parser.parse_args(argv)
    if args.dim >= args.bright:
        parser.error("--dim must be lower than --bright")
    if args.no_light and args.color:
        parser.error("a color needs a light, so it cannot go with --no-light")
    return args


def prepare(args: argparse.Namespace, samples: Any, rate: int) -> Player:
    """A player for the song, at the volume asked for."""
    player = Player(samples, rate, args.volume)
    if args.volume_from_stdin:
        # Unbuffered, because Python can crash on exit while a thread is waiting for the buffered `sys.stdin`.
        lines = open(0, "rb", buffering=0, closefd=False)  # noqa: SIM115
        threading.Thread(target=follow_volume, args=(player, lines), daemon=True).start()
    return player


def play_only(args: argparse.Namespace) -> None:
    """Play the song without a light."""
    check_sound()
    player = prepare(args, *load(args.song))
    print(f"Playing {args.song.name}. Ctrl+C stops.")
    with player:
        while player.playing():
            time.sleep(0.05)


def run(args: argparse.Namespace) -> None:
    if not args.song.is_file():
        raise Problem(f"there is no file {args.song}")
    if args.analyse:
        print(json.dumps(analyse(*load(args.song))))
        return
    if args.clock:
        check_sound()
        player = prepare(args, *load(args.song))
        print(f"Playing {args.song.name}. Ctrl+C stops.", flush=True)
        with player:
            tell_time(player)
        return
    if args.no_light:
        play_only(args)
        return
    min_gap = SAFE_GAP
    if args.no_flash_limit:
        min_gap = FASTEST_GAP
        print(
            "WARNING: the flash limit is off. Fast songs may flash more than three times a second, which can trigger\n"
            "seizures in people with photosensitive epilepsy. Ctrl+C stops.",
            file=sys.stderr,
        )
    check_sound()
    api = Api(args.url)
    light = "/lights/" + urllib.parse.quote(args.light or only_light(api), safe="")
    before = api.request("GET", light)["state"]
    try:
        if args.color:
            api.request("POST", light, {"color": args.color})
        print("Finding the beat...")
        samples, rate = load(args.song)
        beats = thin(find_beats(samples, rate), min_gap)
        if not beats:
            raise Problem(f"could not find a beat in {args.song.name}")
        player = prepare(args, samples, rate)
        api.request("POST", light, {"brightness": args.dim})  # also reconnects the light, so the first beat is on time
        print(f"Playing {args.song.name}. Ctrl+C stops.")
        with player:
            pulse(
                beats,
                bright=args.bright,
                dim=args.dim,
                delay=args.delay / 1000,
                min_gap=min_gap,
                position=player.position,
                playing=player.playing,
                send=lambda level: api.request("POST", light, {"brightness": level}),
            )
    finally:
        for path, body in undo(before, recolored=bool(args.color)):
            api.request("POST", light + path, body)


def terminated(number: int, _frame: object) -> None:
    """Stop as Ctrl+C does, but only once: another signal must not interrupt putting the light back."""
    signal.signal(number, signal.SIG_IGN)
    raise KeyboardInterrupt


def main() -> int:
    signal.signal(signal.SIGTERM, terminated)
    try:
        run(arguments())
    except Problem as err:
        print(f"beat: {err}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
