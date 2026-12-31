"use strict";

// Names and folders of songs, and nothing else: no page and no server, so that tests can use it.
// The server lists songs by path from the songs folder, such as "Party/Late/blue_monday.mp3".

const spaced = (name) => name.replace(/[-_]+/g, " ");
const songTitle = (path) => spaced(path.split("/").pop().replace(/\.[^.]+$/, ""));

/** Sort paths into the folders they are in: { path, title, folders, songs }, where `songs` are still whole paths. */
function songFolders(paths) {
  const top = { path: "", title: "", folders: [], songs: [] };
  const known = new Map([["", top]]);
  const folderAt = (path) => {
    if (known.has(path)) return known.get(path);
    const slash = path.lastIndexOf("/");
    const folder = { path, title: spaced(path.slice(slash + 1)), folders: [], songs: [] };
    known.set(path, folder);
    folderAt(path.slice(0, Math.max(slash, 0))).folders.push(folder);
    return folder;
  };
  for (const path of paths) folderAt(path.slice(0, Math.max(path.lastIndexOf("/"), 0))).songs.push(path);
  return top;
}

if (typeof module !== "undefined") module.exports = { songTitle, songFolders };
