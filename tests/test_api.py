from __future__ import annotations

import httpx
import pytest

from lightcontrol.api import create_app

from .fake import ADDRESS, NAME, FakeStrip


@pytest.fixture
async def api():
    app = create_app(scan_timeout=0.01)
    async with (
        app.router.lifespan_context(app),
        httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client,
    ):
        yield client


async def test_lights_are_listed_even_while_connected(api, scanner) -> None:
    listed = [{"address": ADDRESS, "name": NAME, "model": "H617A", "rssi": -50, "distance": 0.4}]
    assert (await api.get("/lights")).json() == listed
    await api.post("/lights/H617A/on")
    scanner.nearby = []  # a connected light stops announcing itself
    assert (await api.get("/lights")).json() == listed


async def test_lights_are_listed_nearest_first_with_a_connected_one_in_its_place(api, scanner) -> None:
    near, far = ("1", "ihoment_H617A_0001", -40), ("2", "ihoment_H617A_0002", -84)
    scanner.nearby += [near, far]
    await api.get("/lights")
    await api.post(f"/lights/{NAME}/on")
    scanner.nearby = [far, near]
    listed = (await api.get("/lights")).json()
    assert [(each["name"], each["distance"]) for each in listed] == [(near[1], 0.2), (NAME, 0.4), (far[1], 10.0)]


@pytest.mark.parametrize("target", [ADDRESS, NAME, "H617A"])
async def test_details(api, target: str) -> None:
    body = (await api.get(f"/lights/{target}")).json()
    assert (body["model"], body["segment_count"], body["kelvin_range"]) == ("H617A", 15, [2000, 9000])
    assert body["state"]["on"] is False and body["state"]["color"] == "#ffffff"


async def test_effects(api) -> None:
    body = (await api.get("/lights/H617A/effects")).json()
    assert "Sunrise" in body["scenes"] and "energetic" in body["music"] and body["video"] == []
    scene, speed = next(iter(body["scene_speeds"].items()))
    assert scene in body["scenes"]
    too_fast = {"scene": scene, "scene_speed": speed["high"] + 1}
    assert (await api.post("/lights/H617A", json=too_fast)).status_code == 422


async def test_on_off_and_toggle_need_no_body(api, strip: FakeStrip) -> None:
    for action, expected in (("on", True), ("off", False), ("toggle", True)):
        reply = await api.post(f"/lights/H617A/{action}")
        assert reply.status_code == 200 and reply.json()["on"] is expected is strip.on


async def test_change_several_things(api, strip: FakeStrip) -> None:
    reply = await api.post("/lights/H617A", json={"color": [255, 136, 0], "brightness": 40})
    assert reply.status_code == 200, reply.text
    assert (reply.json()["color"], reply.json()["brightness"], reply.json()["on"]) == ("#ff8800", 40, True)
    assert strip.segments[0][1:] == [255, 136, 0]


async def test_segments(api, strip: FakeStrip) -> None:
    reply = await api.post("/lights/H617A/segments", json={"segments": [2], "color": "green"})
    assert reply.json()["segments"][1]["color"] == "#00ff00"
    assert strip.segments[1][1:] == [0, 255, 0]


@pytest.mark.parametrize(
    ("path", "body", "status"),
    [
        ("/lights/H617A", {"brightness": 500}, 422),
        ("/lights/H617A", {"colour": "red"}, 422),
        ("/lights/H617A", {}, 422),
        ("/lights/H617A/parts/top", {"on": True}, 422),
        ("/lights/H6199", {"on": True}, 404),
    ],
)
async def test_mistakes_are_explained(api, strip: FakeStrip, path: str, body: dict, status: int) -> None:
    reply = await api.post(path, json=body)
    assert reply.status_code == status and reply.json()["detail"]
    assert strip.commands == []


async def test_a_refusal_and_an_ambiguous_name(api, strip: FakeStrip, scanner) -> None:
    strip.refuse = True
    assert (await api.post(f"/lights/{ADDRESS}/on")).status_code == 502
    scanner.nearby.append(("11:22:33:44:55:66", "ihoment_H617A_5566", -40))
    await api.get("/lights")
    assert (await api.post("/lights/H617A/on")).status_code == 409


async def test_stopping_the_server_disconnects(strip: FakeStrip) -> None:
    app = create_app(scan_timeout=0.01)
    async with app.router.lifespan_context(app):
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client:
            await client.post("/lights/H617A/on")
        assert strip.clients[0].is_connected
    assert not strip.clients[0].is_connected
