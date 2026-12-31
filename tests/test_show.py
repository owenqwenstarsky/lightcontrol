"""What a timed show makes a light do at each moment, and what it warns about. No light, sound or network."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest
from pydantic import ValidationError

from lightcontrol import show as shows
from lightcontrol.errors import InvalidRequestError
from lightcontrol.show import Look, Show, ShowStore, StaleShowError, Track, compose, limit_flashes, too_fast

BLACK, WHITE, RED, BLUE = (0, 0, 0), (255, 255, 255), (255, 0, 0), (0, 0, 255)
SUNRISE = {"start": 100, "end": 200, "kind": "scene", "name": "Sunrise"}


def track(*rows: list, **more) -> Track:
    return Track(light="A", name="Desk", model="H617A", segments=len(rows), rows=list(rows), **more)


def blinking(gap: int, times: int, color: str = "#ffffff") -> list:
    """On for half of each gap."""
    return [[n * gap + 1000, n * gap + 1000 + gap // 2, color, None] for n in range(times)]


def test_paint_shows_from_its_start_to_its_end_over_the_background() -> None:
    score = compose(track([[100, 200, "#ff0000", None], [200, 300, "#0000ff", None]], [], background="#ffffff"))
    assert score.times == (0, 100, 200, 300)
    assert [look.colors for look in score.looks] == [(WHITE, WHITE), (RED, WHITE), (BLUE, WHITE), (WHITE, WHITE)]
    assert [score.at(time).colors[0] for time in (-50, 99.9, 100, 199, 200, 9999)] == [
        WHITE,
        WHITE,
        RED,
        RED,
        BLUE,
        WHITE,
    ]
    assert [score.next(time) for time in (-50, 0, 100, 300)] == [100, 100, 200, None]


def test_an_empty_track_is_dark_all_along() -> None:
    assert compose(track([], [])).looks == (Look(None, (BLACK, BLACK), 100),)


def test_a_fade_goes_all_the_way_in_steps_a_light_can_follow() -> None:
    score = compose(track([[0, 1000, "#000000", "#0000ff"], [1000, 1100, "#0000ff", None]]))
    blues = [look.colors[0][2] for look in score.looks]
    assert (blues[0], blues[-2], blues[-1]) == (0, 255, 0) and blues[:-1] == sorted(blues[:-1])
    assert 10 <= len(blues) <= 12
    assert compose(track([[0, 1, "#000000", "#0000ff"]])).at(5).colors == (BLACK,)


def test_brightness_goes_in_a_line_from_point_to_point() -> None:
    score = compose(track([], brightness=[[1000, 100], [1500, 50], [1501, 90]]))
    assert [score.at(time).level for time in (0, 1000, 1200, 1500, 1501, 9000)] == [100, 100, 80, 50, 90, 90]
    assert score.sudden[score.times.index(1200)] is False and score.sudden[score.times.index(1501)] is True
    assert compose(track([])).looks[0].level == 100


def test_an_effect_takes_the_whole_light_and_the_paint_is_there_again_after_it() -> None:
    score = compose(track([[50, 400, "#ff0000", None], [400, 500, "#0000ff", None]], effects=[SUNRISE]))
    assert score.times == (0, 50, 100, 200, 400, 500)
    assert score.at(150).effect.name == "Sunrise" and score.at(150).colors == ()
    assert score.at(200) == Look(None, (RED,), 100)


def test_effects_that_touch_have_nothing_between_them() -> None:
    score = compose(track([], effects=[SUNRISE, {**SUNRISE, "start": 200, "end": 300, "name": "Sunset"}]))
    assert [look.effect and look.effect.name for look in score.looks] == [None, "Sunrise", "Sunset", None]


@pytest.mark.parametrize(("count", "expected"), [(4, "aabb"), (3, "abb"), (1, "b"), (2, "ab")])
def test_a_track_stretches_to_another_light(count: int, expected: str) -> None:
    score = compose(track([[0, 9, "#ff0000", None]], [[0, 9, "#0000ff", None]]), count)
    assert score.at(5).colors == tuple({"a": RED, "b": BLUE}[each] for each in expected)


@pytest.mark.parametrize(
    "change",
    [
        {"segments": 2},
        {"rows": [[[100, 100, "#ff0000", None]]]},
        {"rows": [[[100, 200, "#ff0000", None], [150, 300, "#ff0000", None]]]},
        {"rows": [[[300, 400, "#ff0000", None], [100, 200, "#ff0000", None]]]},
        {"rows": [[[-5, 200, "#ff0000", None]]]},
        {"rows": [[[0, 200, "red", None]]]},
        {"brightness": [[100, 50], [100, 60]]},
        {"brightness": [[100, 0]]},
        {"effects": [SUNRISE, {**SUNRISE, "start": 150, "end": 160}]},
        {"effects": [{**SUNRISE, "name": None}]},
        {"effects": [{"start": 0, "end": 1, "kind": "white"}]},
        {
            "effects": [
                {"start": 0, "end": 1, "kind": "painting", "colors": ["#ff0000"], "motion": "sideways", "speed": 1}
            ]
        },
        {"colour": "red"},
    ],
)
def test_impossible_tracks_are_refused(change: dict) -> None:
    with pytest.raises(ValidationError):
        Track.model_validate({**track([]).model_dump(), **change})


def test_a_light_has_one_track() -> None:
    with pytest.raises(ValidationError, match="only one track"):
        Show(tracks=[track([]), track([])])


# Warnings


def test_what_a_light_can_follow_has_no_warning() -> None:
    chase = [[[n * 800 + at * 200, n * 800 + at * 200 + 200, "#ff0000", None] for n in range(5)] for at in range(4)]
    assert too_fast(compose(track(*chase))) == []
    assert too_fast(compose(track([[0, 5000, "#ff0000", "#0000ff"]], []))) == []
    split = track([[1000, 2000, "#ff0000", None]], [[1000, 2000, "#0000ff", None]])
    assert too_fast(compose(split)) == []


def test_what_a_light_cannot_follow_is_found_where_it_is() -> None:
    chase = [
        [[5000 + n * 200 + at * 50, 5050 + n * 200 + at * 50, "#ff0000", None] for n in range(9)] for at in range(4)
    ]
    ((start, end),) = too_fast(compose(track(*chase)))
    assert 5000 <= start < 5200 and 6700 < end < 7500
    rainbow = [[[3000, 9000, f"#0000{at * 16 + 15:02x}", None]] for at in range(15)]
    ((start, end),) = too_fast(compose(track(*rainbow)))
    assert start == 3000 and 4000 < end < 4500, "it takes fifteen commands"
    assert too_fast(compose(track(*([[0, 5000, f"#0000{at * 16 + 15:02x}", "#ff0000"]] for at in range(15)))))


@pytest.mark.parametrize(("gap", "warns"), [(400, False), (200, False), (100, True), (40, True)])
def test_one_colour_can_change_ten_times_a_second(gap: int, warns: bool) -> None:
    assert bool(too_fast(compose(track(blinking(gap, 20))))) is warns


def test_three_flashes_a_second_are_left_alone() -> None:
    for gap in (333, 334, 400, 1000):
        score = compose(track(blinking(gap, 20), []))
        assert limit_flashes(score) == (score, []), gap


@pytest.mark.parametrize("rows", [1, 2, 8])
@pytest.mark.parametrize(("gap", "color"), [(100, "#ffffff"), (200, "#ff0000"), (300, "#0000ff")])
def test_faster_flashes_are_held_back(rows: int, gap: int, color: str) -> None:
    score = compose(track(blinking(gap, 30, color), *([] for _ in range(rows - 1))))
    limited, found = limit_flashes(score)
    lit = [time for time, look in zip(limited.times, limited.looks, strict=True) if any(look.colors[0])]
    assert len(lit) > 3 and all(later - time >= 990 for time, later in zip(lit, lit[3:], strict=False))
    assert found and found[0][0] >= 1000
    assert limited.looks[-1] == score.looks[-1], "it ends as painted"


def test_two_halves_that_take_turns_flash_the_whole_light() -> None:
    first = blinking(400, 20)
    second = [[start + 200, end + 200, color, None] for start, end, color, _ in first]
    assert limit_flashes(compose(track(first)))[1] == []
    third = [[start + 100, start + 200, "#ffffff", None] for start, *_ in first]
    assert limit_flashes(compose(track([[s, s + 60, c, None] for s, _, c, _ in first], third, second)))[1]


def test_brightness_flashes_too_even_during_an_effect() -> None:
    points = [[1000 + n * 100, 100 if n % 2 else 10] for n in range(40)]
    long = {**SUNRISE, "start": 0, "end": 9000}
    assert limit_flashes(compose(track([], effects=[long], brightness=points)))[1]


def test_a_change_that_must_wait_comes_as_soon_as_it_may() -> None:
    row = [*blinking(200, 3), [1600, 9000, "#ffffff", None]]
    limited, found = limit_flashes(compose(track(row)))
    assert limited.at(1700).colors == (BLACK,) and limited.at(2000).colors == (WHITE,)
    assert found == [(1600, 1990)]


def test_colour_fades_do_not_flash() -> None:
    row = [
        [n * 500, n * 500 + 500, "#ff0000", "#00ff00"] if n % 2 else [n * 500, n * 500 + 500, "#00ff00", "#ff0000"]
        for n in range(20)
    ]
    assert limit_flashes(compose(track(row)))[1] == []


def test_a_long_busy_show_is_quick_to_check() -> None:
    rows = [[[n * 100, n * 100 + 100, f"#{(n * 7 + at) % 256:02x}00ff", None] for n in range(3000)] for at in range(15)]
    assert len(shows.warnings(Show(tracks=[track(*rows)]))) == 1


# Saving


def test_a_show_is_saved_beside_its_song(tmp_path: Path) -> None:
    (tmp_path / "Party").mkdir()
    store, song = ShowStore(tmp_path), "Party/song.mp3"
    assert not store.has(song) and store.load(song) == Show()
    saved = store.save(song, Show(tracks=[track([[0, 5, "#ff0000", "#0000ff"]], effects=[SUNRISE])]))
    assert saved.revision == 1 and store.has(song) and store.load(song) == saved
    assert [each.name for each in (tmp_path / "Party").iterdir()] == ["song.mp3.show.json"]


def test_an_older_copy_does_not_replace_a_newer_one(tmp_path: Path) -> None:
    store = ShowStore(tmp_path)
    first = store.save("a.mp3", Show())
    second = store.save("a.mp3", first)
    for work in (lambda: store.save("a.mp3", first), lambda: store.delete("a.mp3", 1)):
        with pytest.raises(StaleShowError):
            work()
    assert store.load("a.mp3") == second
    store.delete("a.mp3", 2)
    assert store.load("a.mp3").revision == 0
    with pytest.raises(StaleShowError):
        store.save("a.mp3", second)


def test_a_damaged_show_is_kept_rather_than_replaced(tmp_path: Path) -> None:
    path = tmp_path / "a.mp3.show.json"
    path.write_text('{"version": 2}')
    with pytest.raises(InvalidRequestError, match="damaged"):
        ShowStore(tmp_path).save("a.mp3", Show())
    assert path.read_text() == '{"version": 2}'


@pytest.mark.skipif(shutil.which("node") is None, reason="needs Node.js")
def test_editing_in_the_web_app() -> None:
    """The editor's rules are in JavaScript, so their tests are too. What they save, the server must accept."""
    ran = subprocess.run(
        ["node", "--test", Path(__file__).with_name("show.test.js")], capture_output=True, text=True, timeout=60
    )
    assert ran.returncode == 0, ran.stdout + ran.stderr
    made = subprocess.run(
        ["node", Path(__file__).with_name("show.test.js"), "--example"], capture_output=True, text=True, timeout=60
    )
    for line in made.stdout.splitlines():
        Track.model_validate_json(line)
    assert len(made.stdout.splitlines()) > 100
