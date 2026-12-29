"""The web app is served whole, beside the API."""

from __future__ import annotations

import json
import re
from pathlib import Path

import httpx
import pytest

import lightcontrol
from lightcontrol import cli
from lightcontrol.api import create_app

WEB = Path(lightcontrol.__file__).with_name("web")


@pytest.fixture
async def site():
    transport = httpx.ASGITransport(create_app(scan_timeout=0.01))
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        yield client


async def test_the_app_and_everything_it_refers_to_are_served(site) -> None:
    page = await site.get("/")
    assert page.status_code == 200 and page.headers["content-type"].startswith("text/html")
    assert page.headers["cache-control"] == "no-cache"
    needed = re.findall(r'(?:href|src)="([^"]+)"', page.text)
    needed += [icon["src"] for icon in json.loads((WEB / "manifest.webmanifest").read_text())["icons"]]
    assert {"app.js", "style.css"} <= set(needed)
    for path in needed:
        assert ":" not in path, "the app must work without the internet"
        assert (await site.get(f"/{path}")).status_code == 200, path


async def test_the_app_does_not_hide_the_api_or_its_documentation(site) -> None:
    assert (await site.get("/docs")).status_code == 200
    assert (await site.get("/lights")).json()[0]["model"] == "H617A"
    assert (await site.get("/nothing")).status_code == 404


@pytest.mark.parametrize(("args", "said"), [([], "add --host 0.0.0.0"), (["--host", "0.0.0.0"], "192.168.1.5:8000")])
def test_serve_says_where_to_open_it(args, said: str, monkeypatch, capsys) -> None:
    import uvicorn

    monkeypatch.setattr(uvicorn, "run", lambda *_args, **_options: None)
    monkeypatch.setattr(cli, "_own_address", lambda: "192.168.1.5")
    assert cli.main(["serve", *args]) == 0
    assert said in capsys.readouterr().out
