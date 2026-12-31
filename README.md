<img src="assets/icon.svg" width="64" height="64" alt="">

# lightcontrol

Control Govee lights directly over Bluetooth, the way the Govee app does: no hub, cloud account or API key. Use it
from Python, from a web app that works well on a phone, or through a REST API.

It covers power, brightness, colour, white temperature, scenes, music and video modes, and individual segments, on
[61 models](#supported-models). It needs Python 3.12 or newer and a computer with Bluetooth.

## Install

From this folder, with Python 3.12 or newer (`python3 --version` may show an older one):

```sh
python3.12 -m venv .venv
source .venv/bin/activate
pip install '.[api]'   # or `pip install .` without the REST API
```

Then see which lights are nearby:

```sh
lightcontrol scan
```

The nearest are listed first, with an estimated distance. It is judged from signal strength, which walls, furniture
and the light itself all affect, so treat it as a rough guide: it can easily be half or double the truth.

If a light is missing, check that it has power and is not connected to the Govee app: most lights accept one
connection at a time. On macOS, allow your terminal under **System Settings → Privacy & Security → Bluetooth**.

### Raspberry Pi

Any Raspberry Pi with Bluetooth will do, or one with a USB Bluetooth adapter. Use the 64-bit Raspberry Pi OS: playing
songs needs it, and on the 32-bit one some packages have to be compiled. Copy this folder over without its `.venv`,
which only works on the computer that made it. Then, in the folder:

```sh
sudo apt install libportaudio2                     # only needed to play songs
curl -LsSf https://astral.sh/uv/install.sh | sh    # then open a new terminal
uv venv --python 3.13
source .venv/bin/activate
uv pip install '.[api]'
lightcontrol scan
```

[uv](https://docs.astral.sh/uv/) fetches a newer Python if the Pi's own is too old, as in the Bookworm release.

- **"No powered Bluetooth adapters found"**: run `sudo rfkill unblock bluetooth`, then `bluetoothctl power on`.
- **Permission denied**: run `sudo usermod -aG bluetooth $USER`, then log out and in again.
- **Songs** play from the Pi, through whichever output it uses by default. The first takes longer to start, as uv
  downloads what it needs. If the light is out of step with the speakers, move **Light timing** under **Pulse
  settings**.

## Python

```python
from lightcontrol.sync import Light, discover

for found in discover():
    print(found.address, found.model, found.name, found.distance)  # nearest first, roughly in metres

with Light("H617A") as light:
    light.set_color("#ff8800")
    light.set_brightness(40)
```

Name a light by its address, Bluetooth name or model, or write `Light()` if only one is nearby.

| Method | |
| --- | --- |
| `turn_on()`, `turn_off()`, `toggle()` | |
| `set_brightness(40)` | 1 to 100 |
| `set_color("orange")` | a name, `"#ff8800"` or `(255, 136, 0)` |
| `set_white(4000)` | kelvin, within `light.kelvin_range` |
| `set_scene("Sunrise")` | one of `light.scenes`, with a `speed` if it is in `light.scene_speeds` |
| `set_music("energetic", sensitivity=50)` | one of `light.music_modes` |
| `set_video("movie")` | one of `light.video_modes`, on TV backlights |
| `set_pattern("Nebula")` | one of `light.patterns`, or `"Surprise"` for a new random one |
| `paint(["#ff0000", ...], motion="twinkle", speed=40)` | a colour for each of `light.light_count` lights, and one of `light.motions` |
| `set_segments([1, 2], color="blue", brightness=30)` | numbered from 1 to `light.segment_count` |
| `set_part("left_bar", False)` | one of `light.parts`, on lamps made of separate lights |
| `set(color="red", brightness=40)` | several changes in one call |
| `live()` | show pictures that change many times a second; see [Game](#game) |
| `restore(state)` | go back to an earlier `light.state` |
| `refresh()`, `light.state` | ask for the current state, or use the last known one |

Setting anything on a light that is off switches it on first. Commands return `True` once the light confirms them, and
raise a `LightError` when something goes wrong. The connection closes after a few idle seconds so that other apps can
use the light, and reopens by itself; `Light(..., idle_timeout=60)` keeps it longer for quicker responses.

With `asyncio`, import from `lightcontrol` instead. The methods are the same:

```python
import asyncio
from lightcontrol import Light

async def main():
    async with Light("H617A") as light:
        await light.set_scene("Sunrise")

asyncio.run(main())
```

## Web app

```sh
lightcontrol serve --host 0.0.0.0
```

This prints two addresses: one to open on this computer, and one for a phone on the same Wi-Fi. The app scans for
lights, nearest first. Choose one to control everything it supports: power, brightness, colour, white, patterns, painting
each light with your finger, scenes, music and video modes, segments and parts, and a [game](#game). On a phone, "Add to Home Screen" makes it open like any other app.

The **Songs** tab plays music on this computer while the light pulses to the beat. It lists the MP3, WAV, FLAC and OGG
files in `songs` in the folder you start the server from; `--songs FOLDER` uses another. Folders inside it show as folders
you click to open. **Volume** sets how loud songs are, also while one plays, and leaves the computer's own volume alone.
It is back at 100% when the server restarts. Links to folders, and anything whose name starts with a dot, are left out.
Turn off **Pulse the light to the beat** to only play the music and leave the light as it is. To choose what lights do at
each moment of a song, see [timed songs](#timed-songs). Songs need [uv](https://docs.astral.sh/uv/). Stop one that
changes a light before the server, or the light keeps the song's colour and brightness.

**There is no authentication.** With `--host 0.0.0.0`, everyone on your network can control your lights, play and
download your songs, and change their timed shows, so use it only on a network you trust, and do not expose it to the
internet. Without it, only this computer can connect.

## REST API

```sh
lightcontrol serve
```

It listens on `http://127.0.0.1:8000`, beside the web app, with interactive documentation at `/docs`.

```sh
curl localhost:8000/lights
curl -X POST localhost:8000/lights/H617A/on
curl -X POST localhost:8000/lights/H617A -H 'Content-Type: application/json' -d '{"color": "#ff8800", "brightness": 40}'
```

| Request | |
| --- | --- |
| `GET /lights` | scan for lights nearby, nearest first, with a rough `distance` in metres |
| `GET /lights/{light}` | what it is, can do and is doing |
| `GET /lights/{light}/effects` | its scenes and their speeds, music modes, video modes, patterns and motions |
| `POST /lights/{light}/on`, `/off`, `/toggle` | |
| `POST /lights/{light}` | any of `on`, `brightness`, and one of `color`, `kelvin`, `scene`, `music`, `video` |
| `POST /lights/{light}/pattern` | a `name`, or `Surprise` for a random one, and `speed` |
| `POST /lights/{light}/paint` | `colors`, one for each light along the strip, with `motion` and `speed` |
| `POST /lights/{light}/segments` | `segments`, with `color` or `kelvin`, and `brightness` |
| `POST /lights/{light}/live` | `colors`, one for each segment, for pictures that change many times a second |
| `POST /lights/{light}/live/stop` | end those, and put the light back to how it was |
| `POST /lights/{light}/parts/{part}` | `on` |
| `GET /beat` | the songs there are, such as `Party/song.mp3`, what is playing and the volume |
| `POST /beat` | play a `song`; with a `light`, pulse it to the beat, with `color`, `bright`, `dim`, `delay` and `flash_limit` |
| `POST /beat/volume` | `volume`, from 0 to 100, for the song playing and the next ones; the reply is empty |
| `POST /beat/stop` | stop, and put the lights back to how they were |
| `GET /show?song=…` | a song's timed show, and which parts of it may not turn out as painted |
| `PUT /show?song=…` | save one, with the `revision` it was changed from |
| `DELETE /show?song=…&revision=…` | delete it, and keep the song |
| `POST /show/play` | play a `song` while its lights perform its show, with `flash_limit` |
| `POST /show/preview` | make the lights follow a page that plays the `song` itself: `position` in milliseconds, and `playing` |
| `POST /show/preview/stop` | end that, and put the lights back to how they were |
| `GET /song/audio?song=…`, `GET /song/analysis?song=…` | the song itself, and its length, beats and loudness |

`{light}` is an address, Bluetooth name or model. Changes reply with the light's new state.

As with the web app, there is no authentication, and only this computer can connect unless you add `--host 0.0.0.0`.

## Patterns

Many strips can show a different colour on every light, which is finer than their segments: an H617E has 30 lights in 15
segments. `set_pattern` starts one of 20 ready-made patterns, such as Nebula, Comet Race, Double Helix, Stained Glass and
Meteor Storm. "Surprise" makes up a new one, named with a number that brings it back. `paint` draws your own.

```python
light.set_pattern("Comet Race")
light.set_pattern("Surprise")
light.paint(["red", "#000", "blue", "#000"], motion="forward", speed=60)  # repeats along the strip
```

Colours are set once and the light moves them by itself, so patterns are smooth and keep going when the computer is off.
They also keep going while a song pulses them to its beat.

## Game

In the web app's **Game** tab you are one segment of the strip, and walk along it with the arrow keys or A and D, or with
buttons on a phone. It needs a light with at least 8 segments that take their own colours.

- **Adventure**: collect every gem to open the exit, then reach it. Cross traps while they are dark, and press space for
  a burst that clears enemies up to two segments away. There are eight levels, which then come round again faster.
- **Free roam**: walk around, and press space to leave your colour behind or to pick it up.

If you walk the wrong way, tick **Swap left and right**. Esc stops, and the light goes back to how it was. So it does a
few seconds after the page is closed.

`live()` is what draws it, for games and animations of your own:

```python
import time
from lightcontrol.sync import Light

with Light("H617E") as light, light.live() as live:
    for place in range(light.segment_count):
        picture = ["#000"] * light.segment_count
        picture[place] = "green"
        live.show(picture)
        time.sleep(0.2)
```

An H617E takes about ten colours a second, and moving a dot takes two: one to light the new place and one to darken
the old. If pictures come faster than that, the light skips to the newest.

## Timed songs

A timed song has a show: what each light does at each moment. In the web app's **Songs** tab, press **Timed** beside a
song to paint one. Time runs across and the light's segments run down, so a colour painted on row 3 between two beats
lights segment 3 between those beats. Add as many lights as you like, each with its own track. A computer suits it best,
though it works on a phone too, where two fingers move and zoom.

| Tool | |
| --- | --- |
| Brush, Box, Fill, Erase, Pick | paint as in any drawing app |
| Sweep | drag from one segment to another, and each lights up in turn |
| Gradient | one colour into another, over time or along the light |
| Select | move, stretch, copy, mirror, reverse, recolour, or repeat every few beats |

- Drag in the **Effects** lane to run a scene, pattern, moving painting or white. It takes the whole light, so paint
  below it shows again when it ends.
- Draw in the **Brightness** lane, or select part of it and pulse it on the beat. Double-click a point to remove it.
- Painting snaps to the beats that were found. If they are off, move them or set a tempo under **Song settings**.
- The song plays in the browser while you edit, and the lights follow, also when you move around while it is paused. Turn
  **Lights follow** off to leave them alone. It connects to each light once, so turn it off and on again for one that was
  out of reach.
- Changes save by themselves, beside the song, as `song.mp3.show.json`. Keep the two together when you move them.

**Play show** then plays it on the computer that runs the server, and the lights go back to how they were at the end.

A light takes about ten commands a second, and each sets one colour on any of its segments. So a split into two colours
is quick, while fifteen new colours at once take over a second. An amber mark shows where a light cannot keep up: it then
skips ahead to stay with the song. Changes that would flash more than three times a second are held back, and marked in
red, as they can trigger seizures in people with photosensitive epilepsy. Ticking **Allow more than three flashes a
second** lifts that. What scenes and patterns do by themselves is not checked.

If a light is early or late, move **Light timing** in its settings.

## Pulse to a song

[`scripts/beat.py`](scripts/beat.py) plays a song on this computer and pulses a light to its beat, through the REST
API. With `lightcontrol serve` running, and [uv](https://docs.astral.sh/uv/) installed to fetch what the script needs:

```sh
uv run scripts/beat.py song.mp3 "#a064ff" --light H617A
```

The light is brightest on each beat and dims until the next, then goes back to how it was when the song ends or you
press Ctrl+C. Leave the colour out to keep the light's own. `--bright 80 --dim 30` makes it gentler, and `--delay 150`
shows the light 150 ms later, for speakers that lag. `--volume 40` plays the song more quietly. It never flashes more
than three times a second, so fast songs pulse on every other beat. `--no-flash-limit` lifts that after a warning:
faster flashing can trigger seizures in people with photosensitive epilepsy.

`--no-light` only plays the song and leaves every light alone. It works without `lightcontrol serve`.

## Supported models

H1771, H1A42, H1A43, H1AB2, H6006, H6008, H600A, H600B, H601C, H6020, H6022, H6042, H6046, H6053, H605C, H6072, H6076,
H607C, H6093, H6097, H6099, H60A1, H60A6, H60B0, H60B2, H6102, H6117, H6125, H6127, H612A, H6138, H6139, H613B, H613C,
H613D, H613E, H6144, H6159, H6179, H617A, H617C, H617E, H617F, H6181, H6182, H618A, H6195, H6199, H619A, H61E5, H61F5,
H66A0, H7020, H7025, H7029, H7046, H705A, H705F, H70B1, H70C2, H8604

What each can do depends on the model and its firmware. Not every one has been tried on real hardware.

## Development

```sh
uv sync --all-extras
uv run pytest
uv run ruff check
```

The tests use a simulated light and never touch Bluetooth. The rules of the game and of editing timed songs are tested
with [Node.js](https://nodejs.org), if it is installed.

## Credits

The Bluetooth protocol comes from [ha-govee-led-ble](https://github.com/teh-hippo/ha-govee-led-ble) by teh-hippo, under
the MIT licence. [What was copied and changed](src/lightcontrol/_engine/README.md) is recorded beside the code. The way
the beat is found comes from [librosa](https://librosa.org) and Dan Ellis's "Beat Tracking by Dynamic Programming". This
project is not affiliated with Govee.
