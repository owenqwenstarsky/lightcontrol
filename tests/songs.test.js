// Sorts songs into folders as the web app does. Run by test_songs.py, or by itself: node --test tests/songs.test.js
"use strict";
const { test } = require("node:test");
const assert = require("node:assert/strict");
const { songTitle, songFolders } = require("../src/lightcontrol/web/songs.js");

test("a song is called by its file name, wherever it is", () => {
  assert.equal(songTitle("blue_monday.mp3"), "blue monday");
  assert.equal(songTitle("Vol. 2/Late-night/blue_monday.live.mp3"), "blue monday.live");
  assert.equal(songTitle(""), "");
});

test("songs are in the folders their paths say", () => {
  const top = songFolders(["a.mp3", "Party/b.mp3", "Party/Late_night/c.mp3", "Vol. 2/Deep/d.mp3", "z.mp3"]);
  assert.deepEqual(top.songs, ["a.mp3", "z.mp3"]);
  assert.deepEqual(top.folders.map((each) => each.title), ["Party", "Vol. 2"]);
  const [party, volume] = top.folders;
  assert.deepEqual(party.songs, ["Party/b.mp3"]);
  assert.deepEqual(party.folders, [
    { path: "Party/Late_night", title: "Late night", folders: [], songs: ["Party/Late_night/c.mp3"] },
  ]);
  assert.deepEqual([volume.songs, volume.folders[0].songs], [[], ["Vol. 2/Deep/d.mp3"]]); // only a folder inside
});

test("folders with the same name in different places stay apart", () => {
  const top = songFolders(["A/Live/x.mp3", "B/Live/x.mp3"]);
  assert.deepEqual(top.folders.map((each) => each.folders[0].path), ["A/Live", "B/Live"]);
});

test("no songs make no folders", () => {
  assert.deepEqual(songFolders([]), { path: "", title: "", folders: [], songs: [] });
});
