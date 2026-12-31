"""Run: .venv/bin/python test_download_retry.py"""
from types import SimpleNamespace
from unittest.mock import patch

from spotybot.downloader import SpotifyDownloader

calls = []


def fake_download(songs):
    calls.append(list(songs))
    # "b" fails twice, "c" always fails
    return [(s, None if s == "c" or (s == "b" and len(calls) < 3) else f"{s}.mp3") for s in songs]


fake = SimpleNamespace(spotdl=SimpleNamespace(download_songs=fake_download))
with patch("time.sleep"):
    out = SpotifyDownloader._download_songs(fake, ["a", "b", "c"])

assert out == [("a", "a.mp3"), ("b", "b.mp3"), ("c", None)], out
assert calls == [["a", "b", "c"], ["b", "c"], ["b", "c"], ["c"]], calls
print("ok")
