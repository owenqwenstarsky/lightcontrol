from __future__ import annotations

import pytest
from bleak.exc import BleakError
from bleak_retry_connector import BleakNotFoundError

from lightcontrol import AmbiguousLightError, LightConnectionError, LightNotFoundError, bluetooth, cli, discover

from .fake import ADDRESS, NAME

QUICK = 0.01
OTHER = ("11:22:33:44:55:66", "ihoment_H617A_5566", -40)


async def test_discover_lists_supported_lights_nearest_first(scanner) -> None:
    scanner.nearby = [(ADDRESS, NAME, -50), OTHER, ("1", "GVH5075_1234", -30), ("2", "Headphones", -20)]
    assert [found.name for found in await discover(QUICK)] == [OTHER[1], NAME]
    everything = await discover(QUICK, include_unsupported=True)
    assert [(found.model, found.supported) for found in everything] == [
        ("H5075", False),
        ("H617A", True),
        ("H617A", True),
    ]


async def test_one_odd_reading_does_not_change_the_order(scanner) -> None:
    steady = [(ADDRESS, NAME, rssi) for rssi in (-50, -48, -51, -50, -75)]
    lucky = [(*OTHER[:2], rssi) for rssi in (-70, -72, -69, -71, -35)]
    scanner.nearby = [*steady, *lucky]
    assert [(found.name, found.rssi) for found in await discover(QUICK)] == [(NAME, -50), (OTHER[1], -70)]


@pytest.mark.parametrize(("rssi", "metres"), [(-30, 0.1), (-59, 1.0), (-84, 10.0)])
async def test_distance_is_estimated_from_the_signal(scanner, rssi: int, metres: float) -> None:
    scanner.nearby = [(ADDRESS, NAME, rssi)]
    assert (await discover(QUICK))[0].distance == metres


async def test_missing_readings_are_ignored_and_never_count_as_near(scanner) -> None:
    scanner.nearby = [(*OTHER[:2], 127), (*OTHER[:2], -127), (ADDRESS, NAME, 127), (ADDRESS, NAME, -90)]
    assert [(found.name, found.rssi) for found in await discover(QUICK)] == [(NAME, -90), (OTHER[1], -127)]
    assert (await discover(QUICK))[1].distance is None


def test_scan_prints_the_nearest_first_with_distances(scanner, capsys) -> None:
    scanner.nearby = [("2", "GVH5075_1234", 127), (ADDRESS, NAME, -59), OTHER]
    assert cli.main(["scan", "--timeout", "0.01"]) == 0
    near, middle, last = capsys.readouterr().out.splitlines()
    assert OTHER[1] in near and "about 0.2 m (-40 dBm)" in near
    assert NAME in middle and "about 1 m (-59 dBm)" in middle
    assert last.endswith("distance unknown  (not supported)")


@pytest.mark.parametrize("target", [ADDRESS, ADDRESS.lower(), NAME, "H617A", "h617a", None])
async def test_find_by_address_name_model_or_nothing(target: str | None) -> None:
    assert (await bluetooth.find(target, timeout=QUICK)).address == ADDRESS


async def test_an_address_is_found_without_waiting_for_the_whole_scan() -> None:
    assert (await bluetooth.find(ADDRESS, timeout=600)).address == ADDRESS


@pytest.mark.parametrize("target", ["H617A", None])
async def test_find_will_not_guess_between_lights(scanner, target: str | None) -> None:
    scanner.nearby.append(OTHER)
    with pytest.raises(AmbiguousLightError, match=OTHER[0]):
        await bluetooth.find(target, timeout=QUICK)
    assert (await bluetooth.find(OTHER[1], timeout=QUICK)).address == OTHER[0]


async def test_find_reports_nothing_seen(scanner) -> None:
    scanner.nearby = []
    with pytest.raises(LightNotFoundError, match="powered"):
        await bluetooth.find(timeout=QUICK)


async def test_a_bluetooth_problem_is_reported(monkeypatch) -> None:
    def unavailable(_callback):
        raise BleakError("Bluetooth device is turned off")

    monkeypatch.setattr(bluetooth, "BleakScanner", unavailable)
    with pytest.raises(LightConnectionError, match="turned off"):
        await discover(QUICK)


async def test_only_a_known_model_ends_the_search_early(scanner, monkeypatch) -> None:
    """On Linux the name, which gives the model, can come in a later packet than the address."""
    accepted = []

    async def scan(_timeout, done):
        found = (await real(QUICK))[0]
        accepted.append(done(found))
        return [found]

    real = bluetooth._scan
    monkeypatch.setattr(bluetooth, "_scan", scan)
    scanner.nearby = [(ADDRESS, "", -50)]
    await bluetooth.find(ADDRESS)
    await bluetooth.find(ADDRESS, model="H617A")
    scanner.nearby = [(ADDRESS, NAME, -50)]
    await bluetooth.find(ADDRESS)
    assert accepted == [False, True, True]


@pytest.mark.parametrize(
    ("linux", "known", "connects"), [(True, True, True), (True, False, False), (False, False, True)]
)
async def test_linux_is_asked_whether_it_still_knows_the_light(monkeypatch, linux, known, connects) -> None:
    tried = []

    async def get_device(address: str) -> object:
        return address if known else None

    async def establish(*_args: object, **_options: object) -> str:
        tried.append(True)
        return "client"

    monkeypatch.setattr(bluetooth, "_LINUX", linux)
    monkeypatch.setattr(bluetooth, "get_device", get_device)
    monkeypatch.setattr(bluetooth, "establish_connection", establish)
    (found,) = await discover(QUICK)
    if connects:
        assert await bluetooth.open_connection(found, lambda _client: None) == "client"
    else:
        with pytest.raises(BleakNotFoundError):
            await bluetooth.open_connection(found, lambda _client: None)
    assert bool(tried) is connects
