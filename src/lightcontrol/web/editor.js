"use strict";

// The page for painting a timed show: time runs across, and the segments of each light run down.
// show.js has the rules for editing, and app.js the controls that this page shares with the rest of the app.

const TOOLS = [
  ["brush", "Brush", "B", "Drag to paint."],
  ["box", "Box", "R", "Drag a box to fill it."],
  ["sweep", "Sweep", "S", "Drag from one segment to another, and each lights up in turn."],
  ["fill", "Fill", "F", "Click to colour everything of one colour that touches."],
  ["gradient", "Gradient", "G", "Drag a box to blend two colours across it."],
  ["erase", "Erase", "E", "Drag over paint, effects or brightness points to remove them."],
  ["pick", "Pick", "I", "Click to take a colour from the painting."],
  ["select", "Select", "V", "Drag a box, also over the lanes. Then drag it to move, or its ends to stretch. Hold Alt to copy."],
];
const SNAPS = [["0", "Off"], ["0.25", "¼ beat"], ["0.5", "½ beat"], ["1", "Beat"], ["4", "Bar"]];
const EFFECT_NAMES = { pattern: "Pattern", scene: "Scene", painting: "Painting", white: "White" };

// Sizes on the timeline, in pixels
const OVERVIEW = 22;
const RULER = 78;
const EFFECT_LANE = 30;
const LEVEL_LANE = 60;
const LANE_GAP = 6;
const EDGE = 8; // how close to an end counts as on it
const CLOSEST = 2; // pixels for each millisecond

const PEAK_RATE = 100; // loudnesses a second, as the server measures them
const PREVIEW_EVERY = 1000; // milliseconds; the server lets go of the lights when it hears nothing for five seconds
const PREVIEW_IDLE = 120_000; // after this long without doing anything, the lights are let go

const INK = { ground: "#0d0c0b", row: "#1b1918", line: "#2b2825", bar: "#57514b", text: "#b3aca3", bright: "#f4f1ec", warn: "#ffc46b", bad: "#ff9a8a" };

let lettingGo = Promise.resolve(); // until lights that followed a show are back to how they were

function showPage(song) {
  let here = true;
  let shown = null;
  const where = `song=${encodeURIComponent(song)}`;
  $("view").className = "show";

  const last = memory.get("last", null);
  const back = () => h("a", { class: "button back", href: last ? `#/light/${encodeURIComponent(last.address)}` : "#/" }, "‹ Songs");

  async function load() {
    open(songTitle(song), h("div", { class: "stack" }, h("div", {}, back()), heading(songTitle(song)),
      h("div", { class: "scanning" }), h("p", { class: "quiet", role: "status" }, "Opening the song…")));
    try {
      const saved = await api(`/show?${where}`);
      const audio = new Audio();
      const duration = await songLength(audio, where);
      if (here) shown = editor({ song, where, saved, audio, duration, back });
      else audio.removeAttribute("src");
    } catch (error) {
      if (!here) return;
      open(songTitle(song), h("div", { class: "stack" }, h("div", {}, back()), heading("Could not open this song"),
        h("p", { class: "bad" }, error.message),
        h("div", {}, h("button", { type: "button", class: "main", onclick: load }, "Try again"))));
    }
  }

  load();
  return {
    leave() {
      here = false;
      shown?.leave();
    },
    wake: () => shown?.wake(),
  };
}

/** Load a song into an audio element. Returns how long it is, in milliseconds. */
async function songLength(audio, where) {
  const known = new Promise((resolve, reject) => {
    audio.addEventListener("loadedmetadata", () => resolve(audio.duration * 1000), { once: true });
    audio.addEventListener("error", () => reject(new Error("This browser cannot play this song. Try another browser, or an MP3 file.")), { once: true });
  });
  audio.preload = "auto";
  audio.src = `/song/audio?${where}`;
  const length = await known;
  // Browsers do not know the length of some files, but the server does once it has looked at the whole song.
  return Math.floor(Number.isFinite(length) ? length : (await api(`/song/analysis?${where}`)).duration * 1000);
}

function editor({ song, where, saved, audio, duration, back }) {
  let here = true;
  const cleanups = [];
  const listen = (target, name, handler, options) => {
    target.addEventListener(name, handler, options);
    cleanups.push(() => target.removeEventListener(name, handler, options));
  };

  // What is being edited

  const edits = new Edits({ version: 1, grid: saved.show.grid, tracks: saved.show.tracks });
  let revision = saved.show.revision;
  let warnings = new Map(saved.show.tracks.map((track, at) => [track.light, saved.warnings[at]]));
  let analysis = null; // the song's beats and loudness, once the server has found them
  let draft = null; // { light, track }: what an edit in progress would make of a track
  let copied = null;
  let selection = null; // { light, start, end, top, bottom }
  let chosen = null; // { light, start } of the effect whose settings show
  let active = saved.show.tracks[0]?.light ?? null; // the light last worked on, which is where a paste goes

  const kept = memory.get("show editor", {});
  const options = {
    color: kept.color ?? "#a064ff", second: kept.second ?? "#0000ff", size: kept.size ?? 1, along: kept.along ?? false,
    sweep: kept.sweep ?? 0.5, snap: kept.snap ?? 0.5, repeat: kept.repeat ?? 4, bright: kept.bright ?? 100, dim: kept.dim ?? 20,
    lights: kept.lights ?? true, late: kept.late ?? 0,
  };
  const keep = () => memory.set("show editor", options);
  let tool = "brush";
  let toolBefore = "brush";
  let loop = false;
  let flashLimit = true; // not remembered: turning it off should be a choice each time

  const tracks = () => edits.now.tracks;
  const trackOf = (light) => tracks().find((track) => track.light === light);
  const shownTrack = (track) => (draft?.light === track.light ? draft.track : track);

  // Beats

  let beats = [];
  let lines = []; // what times snap to
  let bars = [];
  function layGrid() {
    beats = beatTimes(analysis?.beats ?? [], edits.now.grid, duration);
    bars = gridLines(beats, BEATS_IN_BAR, edits.now.grid.bar);
    lines = gridLines(beats, options.snap, edits.now.grid.bar);
  }
  const beatGap = () => (beats.length > 1 ? (beats.at(-1) - beats[0]) / (beats.length - 1) : 500);
  const cell = (time) => cellAt(lines, clamp(time, 0, duration - 1), 8 / view.scale, duration);

  /** Everything that follows from the show, after it changed. */
  function changed() {
    layGrid();
    if (selection && !trackOf(selection.light)) selection = null;
    if (chosen && !chosenEffect()) chosen = null;
    if (!trackOf(active)) active = tracks()[0]?.light ?? null;
    syncTracks();
    syncPanel();
    undo.disabled = !edits.past.length;
    redo.disabled = !edits.future.length;
    draw();
  }

  function edit(next, kind = null) {
    if (next === edits.now) return;
    edits.push(next, kind);
    saver.later();
    touch();
    changed();
  }
  const editTrack = (light, track, kind) => {
    if (track !== trackOf(light)) edit({ ...edits.now, tracks: tracks().map((each) => (each.light === light ? track : each)) }, kind);
  };

  function step(back) {
    if (!(back ? edits.undo() : edits.redo())) return;
    draft = drag = null;
    saver.later();
    touch();
    changed();
  }

  // Saving, by itself, shortly after each change

  const savedNote = h("span", { class: "quiet small", role: "status" }, revision ? "Saved" : "");
  const saver = {
    waiting: false,
    busy: false,
    stopped: false, // for good, as this copy is not the latest any more
    timer: 0,
    later(delay = 400) {
      if (this.stopped) return;
      this.waiting = true;
      savedNote.textContent = "Saving…";
      clearTimeout(this.timer);
      this.timer = setTimeout(() => this.save(), delay);
    },
    async save() {
      clearTimeout(this.timer);
      if (this.busy || !this.waiting || this.stopped) return;
      [this.busy, this.waiting] = [true, false];
      const sent = edits.now;
      let again = 0;
      try {
        const reply = await api(`/show?${where}`, { ...sent, revision }, "PUT");
        revision = reply.revision;
        warnings = new Map(sent.tracks.map((track, at) => [track.light, reply.warnings[at]]));
        if (!this.waiting) savedNote.textContent = "Saved";
        if (here) {
          syncTracks();
          draw();
        }
      } catch (error) {
        this.waiting = true;
        if (error.status === 409) {
          this.stopped = true;
          savedNote.textContent = "Not saved";
          conflict.hidden = false;
          if (!here) toast(`The last changes to ${songTitle(song)} were not saved: it was changed somewhere else.`);
        } else {
          again = 3000;
          savedNote.textContent = "Not saved yet, trying again";
          toast(error.message);
        }
      } finally {
        this.busy = false;
      }
      if (this.waiting && !this.stopped) this.later(again);
    },
    /** Wait until everything is saved. False if it cannot be. */
    async all() {
      while (this.busy || this.waiting) {
        if (this.stopped) return false;
        if (this.busy) await new Promise((resolve) => setTimeout(resolve, 20));
        else {
          await this.save();
          if (this.waiting && !this.busy) return false;
        }
      }
      return true;
    },
  };
  const conflict = h("p", { class: "warn", role: "alert", hidden: true },
    "This show was changed somewhere else, such as in another tab, so changes here are no longer saved. ",
    h("button", { type: "button", onclick: () => route() }, "Open the latest"));
  listen(window, "beforeunload", (event) => {
    if ((saver.waiting || saver.busy) && !saver.stopped) event.preventDefault();
  });

  // Playing. The browser plays the song, and the server is told where it is, so that the lights can follow.

  const now = () => clamp(audio.currentTime * 1000, 0, duration);
  const playing = () => !audio.paused && !audio.ended;

  function seek(time) {
    audio.currentTime = clamp(time, 0, Math.max(0, duration - 1)) / 1000;
    touch();
    draw();
  }

  async function play() {
    if (playing()) return void audio.pause();
    if (beat && beat.phase !== "idle") return toast("A song is playing on the computer. Stop it first.");
    if (loop && !inLoop(now())) audio.currentTime = loopSpan()[0] / 1000;
    else if (now() >= duration - 50) audio.currentTime = 0;
    try {
      await audio.play();
    } catch (error) {
      if (error.name !== "AbortError") toast("The browser could not play this song.");
    }
  }
  const loopSpan = () => (selection ? [selection.start, selection.end] : [0, duration]);
  const inLoop = (time) => time >= loopSpan()[0] && time < loopSpan()[1];

  let frame = 0;
  function run() {
    frame = 0;
    if (!playing()) return paint();
    if (loop && !inLoop(now())) audio.currentTime = loopSpan()[0] / 1000;
    const x = (now() - view.start) * view.scale;
    if (!drag && (x < 0 || x > width * 0.92)) moveView(now() - (width * 0.08) / view.scale);
    paint();
    frame = requestAnimationFrame(run);
  }
  for (const name of ["play", "pause", "ended", "seeked"]) {
    listen(audio, name, () => {
      if (!here) return;
      if (name === "ended" && loop) {
        audio.currentTime = loopSpan()[0] / 1000;
        audio.play().catch(() => {});
      }
      playButton.textContent = playing() ? "Pause" : "Play";
      if (playing() && !frame) frame = requestAnimationFrame(run);
      touch();
      draw();
    });
  }

  const follow = { used: false, busy: false, again: false, trip: 0, status: {}, problem: null, latest: -Infinity };
  /** Something was done, so the lights should follow. */
  function touch() {
    follow.latest = performance.now();
    tell();
  }

  async function tell() {
    const wanted = here && options.lights && tracks().length > 0 && (!beat || beat.phase === "idle");
    if (!wanted) return;
    if (follow.busy) {
      follow.again = true; // the newest place, once the answer is here
      return;
    }
    [follow.busy, follow.again, follow.used] = [true, false, true];
    const began = performance.now();
    try {
      const reply = await api("/show/preview", {
        song, position: Math.max(-1000, now() - options.late + (playing() ? follow.trip / 2 : 0)), playing: playing(), flash_limit: flashLimit,
      });
      follow.trip = Math.min(200, performance.now() - began);
      [follow.status, follow.problem] = [reply.lights, null];
    } catch (error) {
      [follow.status, follow.problem] = [{}, error.message];
    } finally {
      follow.busy = false;
    }
    if (!here) return;
    syncStatus();
    if (follow.again) tell();
  }

  async function letGo() {
    if (!follow.used) return;
    follow.used = false;
    while (follow.busy) await new Promise((resolve) => setTimeout(resolve, 20)); // or it would begin again
    follow.status = {};
    if (here) syncStatus();
    await api("/show/preview/stop", {}).catch(() => {}); // the server does it by itself in a moment
  }

  const heartbeat = setInterval(() => {
    if (playing() || performance.now() - follow.latest < PREVIEW_IDLE) tell();
    else letGo();
  }, PREVIEW_EVERY);

  async function playOnComputer() {
    audio.pause();
    if (!(await saver.all())) return toast("The latest changes could not be saved, so this would play an older show.");
    await letGo();
    beatRequest("/show/play", { song, flash_limit: flashLimit });
  }

  // What part of the song is in view

  let width = 600;
  const view = { start: 0, scale: 0 }; // milliseconds, and pixels for each
  const fit = () => width / duration;
  function moveView(start, scale = view.scale) {
    view.scale = clamp(scale, Math.min(fit(), CLOSEST), CLOSEST);
    view.start = clamp(start, 0, Math.max(0, duration - width / view.scale));
    draw();
  }
  /** Zoom around a place, which stays where it is. */
  const zoom = (factor, x = clamp((now() - view.start) * view.scale, 0, width)) => {
    const time = view.start + x / view.scale;
    const scale = clamp(view.scale * factor, Math.min(fit(), CLOSEST), CLOSEST);
    moveView(time - x / scale, scale);
  };
  const xOf = (time) => (time - view.start) * view.scale;

  function wheel(event) {
    if (event.ctrlKey || event.metaKey) { // which is also what pinching a trackpad sends
      event.preventDefault();
      zoom(Math.exp(-clamp(event.deltaY, -60, 60) * 0.012), event.offsetX);
    } else if (event.shiftKey || Math.abs(event.deltaX) > Math.abs(event.deltaY)) {
      event.preventDefault();
      moveView(view.start + (event.deltaX || event.deltaY) / view.scale);
    }
  }

  // Drawing

  function surface(height, label) {
    const canvas = h("canvas", { "aria-label": label, role: "img" });
    canvas.style.height = `${height}px`;
    const each = { canvas, height, pen: canvas.getContext("2d") };
    canvas.addEventListener("wheel", wheel, { passive: false });
    return each;
  }

  /** Make it as sharp as the screen, and start with a clean sheet. */
  function clean({ canvas, height, pen }) {
    const sharp = devicePixelRatio || 1;
    const [across, down] = [Math.round(width * sharp), Math.round(height * sharp)];
    if (canvas.width !== across || canvas.height !== down) [canvas.width, canvas.height] = [across, down];
    pen.setTransform(sharp, 0, 0, sharp, 0, 0);
    pen.fillStyle = INK.ground;
    pen.fillRect(0, 0, width, height);
  }

  let waiting = 0;
  function draw() {
    if (!here || frame) return; // while playing, every frame is drawn anyway
    waiting ||= requestAnimationFrame(() => {
      waiting = 0;
      if (here) paint();
    });
  }

  function paint() {
    if (!view.scale) return;
    clock.textContent = `${timeText(now())} / ${timeText(duration)}`;
    paintRuler();
    for (const track of tracks()) paintTrack(rows.get(track.light), shownTrack(track));
  }

  /** The lines in view, from a sorted list, unless they would be too close together to tell apart. */
  function linesInView(list, closest) {
    const from = placeAfter(list, view.start - 1);
    const found = list.slice(from, placeAfter(list, view.start + width / view.scale));
    return found.length && (width / found.length) >= closest ? found : [];
  }

  const ruler = surface(RULER, "The song, with its beats");
  function paintRuler() {
    clean(ruler);
    const { pen } = ruler;
    const wave = (top, height, start, scale, color) => {
      if (!analysis) return;
      pen.fillStyle = color;
      const { peaks } = analysis;
      for (let x = 0; x < width; x++) {
        const from = Math.floor(((start + x / scale) / 1000) * PEAK_RATE);
        const to = Math.max(from + 1, Math.floor(((start + (x + 1) / scale) / 1000) * PEAK_RATE));
        let peak = 0;
        for (let at = from; at < to && at < peaks.length; at++) peak = Math.max(peak, peaks[at]);
        const tall = Math.max(1, (peak / 100) * (height - 4));
        pen.fillRect(x, top + (height - tall) / 2, 1, tall);
      }
    };
    // The whole song, and which part of it is in view
    pen.fillStyle = INK.row;
    pen.fillRect(0, 0, width, OVERVIEW);
    wave(0, OVERVIEW, 0, fit(), "#57514b");
    pen.fillStyle = "rgba(244, 241, 236, 0.16)";
    pen.fillRect(view.start * fit(), 0, Math.max(3, (width / view.scale) * fit()), OVERVIEW);
    pen.fillStyle = INK.bright;
    pen.fillRect(now() * fit() - 0.5, 0, 1, OVERVIEW);
    // The part in view
    const top = OVERVIEW + 16;
    wave(top, RULER - top, view.start, view.scale, "#7a726a");
    if (selection || loop) {
      const [start, end] = loopSpan();
      pen.fillStyle = loop ? "rgba(255, 196, 107, 0.16)" : "rgba(244, 241, 236, 0.1)";
      pen.fillRect(xOf(start), OVERVIEW, (end - start) * view.scale, RULER - OVERVIEW);
    }
    pen.fillStyle = "rgba(244, 241, 236, 0.18)";
    for (const beat of linesInView(beats, 8)) pen.fillRect(Math.round(xOf(beat)), RULER - 10, 1, 10);
    pen.font = "11px system-ui, sans-serif";
    pen.textBaseline = "middle";
    // Without beats, count seconds
    const every = [1, 2, 5, 10, 30, 60].find((seconds) => seconds * 1000 * view.scale >= 56) ?? 120;
    const marks = bars.length ? bars.map((time, at) => [time, String(at + 1)])
      : Array.from({ length: Math.ceil(duration / 1000 / every) }, (_, n) => [n * every * 1000, timeText(n * every * 1000).slice(0, -3)]);
    let free = -Infinity; // so that numbers do not touch
    for (const [time, text] of marks) {
      const x = xOf(time);
      if (x < -40 || x > width) continue;
      if (x < free) continue;
      pen.fillStyle = INK.bar;
      pen.fillRect(Math.round(x), OVERVIEW, 1, RULER - OVERVIEW);
      pen.fillStyle = INK.text;
      pen.fillText(text, x + 4, OVERVIEW + 9);
      free = x + 34;
    }
    pen.fillStyle = INK.bright;
    pen.fillRect(xOf(now()) - 1, OVERVIEW, 2, RULER - OVERVIEW);
  }

  /** Where everything is in a track, from top to bottom. */
  function layout(track) {
    const count = track.rows.length;
    const tall = count === 1 ? 44 : clamp(Math.round(260 / count), 7, 24);
    const top = EFFECT_LANE + LANE_GAP;
    const levels = top + tall * count + LANE_GAP;
    return { count, tall, top, levels, height: levels + LEVEL_LANE };
  }
  const levelY = (levels, level) => levels + 6 + ((100 - level) / 99) * (LEVEL_LANE - 12);

  function paintTrack(row, track) {
    const { count, tall, top, levels, height } = layout(track);
    row.surface.height = height;
    clean(row.surface);
    const { pen } = row.surface;
    const until = view.start + width / view.scale;
    pen.fillStyle = INK.row;
    pen.fillRect(0, 0, width, EFFECT_LANE);
    pen.fillStyle = INK.row;
    pen.fillRect(0, levels, width, LEVEL_LANE);
    pen.fillStyle = track.background === "#000000" ? INK.row : track.background;
    pen.fillRect(0, top, width, tall * count);

    // Lines between beats are below the paint, so that colours stay true
    const down = (list, closest, color) => {
      pen.fillStyle = color;
      for (const time of linesInView(list, closest)) pen.fillRect(Math.round(xOf(time)), 0, 1, height);
    };
    down(lines, 9, "#24211f");
    down(beats, 6, INK.line);
    down(bars, 4, "#443f3a");

    const seam = tall > 10 ? 1 : 0;
    track.rows.forEach((spans, n) => {
      const y = top + n * tall;
      for (let at = placeAfter(spans, view.start, (span) => span[1]); at < spans.length && spans[at][0] < until; at++) {
        const [start, end, color, to] = spans[at];
        const [x, across] = [xOf(start), Math.max(1, (end - start) * view.scale)];
        if (to) {
          const blend = pen.createLinearGradient(x, 0, x + across, 0);
          blend.addColorStop(0, color);
          blend.addColorStop(1, to);
          pen.fillStyle = blend;
        } else pen.fillStyle = color;
        pen.fillRect(x, y, across, tall - seam);
        if (color === "#000000" && !to) { // painted dark, which is not the same as not painted
          pen.strokeStyle = INK.bar;
          pen.lineWidth = 1;
          pen.strokeRect(x + 0.5, y + 0.5, across - 1, tall - seam - 1);
        }
      }
    });

    for (const effect of track.effects) {
      if (effect.end <= view.start || effect.start >= until) continue;
      paintEffect(pen, track, effect, { top, bottom: top + tall * count });
    }
    paintLevels(pen, track.brightness, levels, until);

    const problems = warnings.get(track.light);
    const stripe = (spans, color, y) => {
      pen.fillStyle = color;
      for (const [start, end] of spans ?? []) pen.fillRect(xOf(start), y, Math.max(3, (end - start) * view.scale), 3);
    };
    stripe(problems?.fast, INK.warn, top - 5);
    stripe(problems?.flashes, INK.bad, top - 2);

    pen.font = "11px system-ui, sans-serif";
    pen.textBaseline = "middle";
    const label = (text, y) => {
      pen.fillStyle = "rgba(13, 12, 11, 0.6)";
      pen.fillRect(0, y - 8, pen.measureText(text).width + 8, 16);
      pen.fillStyle = INK.text;
      pen.fillText(text, 4, y);
    };
    if (!track.effects.some((each) => xOf(each.start) < 60 && xOf(each.end) > 0)) label("Effects", EFFECT_LANE / 2);
    label("Brightness", levels + LEVEL_LANE - 9);

    if (selection?.light === track.light) paintSelection(pen, { count, tall, top, levels, height });
    pen.fillStyle = INK.bright;
    pen.fillRect(xOf(now()) - 1, 0, 2, height);
    paintStrip(row, track);
  }

  function paintEffect(pen, track, effect, painted) {
    const [x, across] = [xOf(effect.start), (effect.end - effect.start) * view.scale];
    pen.fillStyle = "rgba(21, 20, 19, 0.78)"; // the paint below does not show while an effect runs
    pen.fillRect(x, painted.top, across, painted.bottom - painted.top);
    const current = chosen?.light === track.light && chosen.start === effect.start;
    pen.save();
    pen.beginPath();
    pen.rect(x + 0.5, 1, Math.max(2, across - 1), EFFECT_LANE - 2);
    pen.fillStyle = "#3d3935";
    pen.fill();
    pen.strokeStyle = current ? INK.bright : "#6b645c";
    pen.lineWidth = current ? 2 : 1;
    pen.stroke();
    pen.clip();
    const colors = effectColors(track, effect);
    colors.forEach((color, at) => {
      pen.fillStyle = color;
      pen.fillRect(x + (across * at) / colors.length, EFFECT_LANE - 6, across / colors.length + 1, 4);
    });
    pen.font = "12px system-ui, sans-serif";
    pen.textBaseline = "middle";
    pen.fillStyle = INK.bright;
    pen.fillText(effectName(effect), Math.max(x, 0) + 6, EFFECT_LANE / 2 - 2);
    pen.restore();
  }

  function paintLevels(pen, points, levels, until) {
    pen.beginPath();
    pen.moveTo(0, levelY(levels, levelAt(points, view.start)));
    const from = placeAfter(points, view.start, (point) => point[0]);
    const inView = [];
    for (let at = from; at < points.length && points[at][0] < until; at++) inView.push(points[at]);
    for (const [time, level] of inView) pen.lineTo(xOf(time), levelY(levels, level));
    pen.lineTo(width, levelY(levels, levelAt(points, until)));
    pen.strokeStyle = INK.bright;
    pen.lineWidth = 1.5;
    pen.stroke();
    pen.lineTo(width, levels + LEVEL_LANE);
    pen.lineTo(0, levels + LEVEL_LANE);
    pen.fillStyle = "rgba(244, 241, 236, 0.1)";
    pen.fill();
    if (inView.length > width / 6) return; // too close together to take hold of
    pen.fillStyle = INK.bright;
    for (const [time, level] of inView) pen.fillRect(xOf(time) - 2.5, levelY(levels, level) - 2.5, 5, 5);
  }

  function paintSelection(pen, { count, tall, top, levels, height }) {
    const y = selection.top === EFFECTS_ROW ? 1 : top + selection.top * tall;
    const bottom = selection.bottom === count ? height - 1 : selection.bottom === EFFECTS_ROW ? EFFECT_LANE : top + (selection.bottom + 1) * tall;
    const from = selection.top === count ? levels : y;
    const [x, across] = [xOf(selection.start), (selection.end - selection.start) * view.scale];
    pen.fillStyle = "rgba(138, 184, 255, 0.14)";
    pen.fillRect(x, from, across, bottom - from);
    pen.strokeStyle = "#8ab8ff";
    pen.lineWidth = 1.5;
    pen.strokeRect(x, from, across, bottom - from);
    pen.fillStyle = "#8ab8ff";
    for (const end of [x, x + across]) pen.fillRect(end - 2, (from + bottom) / 2 - 8, 4, 16);
  }

  /** What the light shows at this moment, as on the light's own page. */
  function paintStrip(row, track) {
    const look = lookAt(track, now());
    const colors = look.effect ? effectColors(track, look.effect) : look.colors;
    const key = `${colors} ${look.level}`;
    if (row.strip.dataset.shows === key) return;
    row.strip.dataset.shows = key;
    while (row.strip.children.length > colors.length) row.strip.lastChild.remove();
    while (row.strip.children.length < colors.length) row.strip.append(h("span"));
    colors.forEach((color, at) => row.strip.children[at].style.setProperty("--shown", color));
    row.strip.style.opacity = 0.35 + 0.65 * (look.level / 100);
  }

  // What each light offers, asked for when it is needed, as that connects to it

  const offers = new Map(); // by address: { light_count, kelvin_range, patterns, … }, or { problem }, or { loading }
  async function askOffers(light) {
    if (offers.get(light)?.loading) return;
    offers.set(light, { loading: true });
    syncPanel();
    try {
      const details = await api(lightPath(light));
      offers.set(light, { ...details, ...(await api(`${lightPath(light)}/effects`)) });
    } catch (error) {
      offers.set(light, { problem: error.message });
    }
    if (!here) return;
    syncPanel();
    draw();
  }

  const effectName = (effect) => (effect.kind === "white" ? `White ${effect.kelvin} K` : effect.name ?? "Painting");
  function effectColors(track, effect) {
    if (effect.colors) return effect.colors;
    if (effect.kelvin) return [kelvinHex(effect.kelvin)];
    return offers.get(track.light)?.patterns?.find((each) => each.name === effect.name)?.colors ?? ["#8a8178"];
  }

  // Using the tools. What a drag would do shows at once, and counts as one edit when it ends.

  let drag = null; // { move(place, event), end(), cancel() }
  const fingers = new Map();
  let pinch = null;

  function placeOf(row, event) {
    const track = trackOf(row.light);
    const { left, top: above } = row.surface.canvas.getBoundingClientRect();
    const [x, y] = [event.clientX - left, event.clientY - above];
    const { count, tall, top, levels } = layout(track);
    const n = y < top - LANE_GAP / 2 ? EFFECTS_ROW : y > levels - LANE_GAP / 2 ? count : clamp(Math.floor((y - top) / tall), 0, count - 1);
    const level = clamp(Math.round(100 - ((y - levels - 6) / (LEVEL_LANE - 12)) * 99), 1, 100);
    return { x, y, row: n, segment: clamp(Math.floor((y - top) / tall), 0, count - 1), time: clamp(view.start + x / view.scale, 0, duration), level };
  }

  function handle(row) {
    const { canvas } = row.surface;
    canvas.addEventListener("pointerdown", (event) => {
      if (event.button > 1 || !trackOf(row.light)) return;
      event.preventDefault();
      document.activeElement?.blur?.(); // so that keys go to the timeline
      canvas.setPointerCapture?.(event.pointerId);
      fingers.set(event.pointerId, event);
      if (fingers.size > 1) {
        drag?.cancel?.();
        drag = draft = null;
        pinch = pinchOf();
        return draw();
      }
      active = row.light;
      const track = trackOf(row.light);
      const place = placeOf(row, event);
      drag = event.button === 1 ? panDrag(event) : dragFor(track, place, event);
      drag?.move?.(place, event);
      draw();
    });
    canvas.addEventListener("pointermove", (event) => {
      if (fingers.has(event.pointerId)) fingers.set(event.pointerId, event);
      if (pinch) return movePinch();
      if (!trackOf(row.light)) return;
      const place = placeOf(row, event);
      readout.textContent = `${timeText(place.time)} · ${place.row === EFFECTS_ROW ? "Effects" : place.row === trackOf(row.light).rows.length ? `Brightness ${place.level}%` : `Segment ${place.row + 1}`}`;
      if (!drag) canvas.style.cursor = cursorAt(trackOf(row.light), place);
      if (!drag?.move) return;
      if (!drag.still) { // go along when it reaches an end of the view
        if (place.x > width - 12) moveView(view.start + 12 / view.scale);
        else if (place.x < 12) moveView(view.start - 12 / view.scale);
      }
      drag.move(place, event);
      draw();
    });
    const lift = (event, done) => {
      if (!fingers.delete(event.pointerId)) return;
      if (pinch) {
        if (!fingers.size) pinch = null;
        return;
      }
      const ending = drag;
      drag = null;
      if (done) ending?.end?.();
      else ending?.cancel?.();
      draft = null;
      draw();
    };
    canvas.addEventListener("pointerup", (event) => lift(event, true));
    canvas.addEventListener("pointercancel", (event) => lift(event, false));
    canvas.addEventListener("pointerleave", () => (readout.textContent = ""));
    canvas.addEventListener("dblclick", (event) => {
      const track = trackOf(row.light);
      const place = track && placeOf(row, event);
      const point = place?.row === track?.rows.length && pointNear(track, place);
      if (point) editTrack(track.light, { ...track, brightness: track.brightness.filter((each) => each !== point) });
    });
  }

  // Two fingers move and zoom
  function pinchOf() {
    const [one, other] = [...fingers.values()];
    return { x: (one.clientX + other.clientX) / 2, y: (one.clientY + other.clientY) / 2, apart: Math.max(20, Math.abs(one.clientX - other.clientX)) };
  }
  function movePinch() {
    if (fingers.size < 2) return;
    const next = pinchOf();
    const left = ruler.canvas.getBoundingClientRect().left;
    moveView(view.start - (next.x - pinch.x) / view.scale);
    zoom(next.apart / pinch.apart, next.x - left);
    scrollBy(0, pinch.y - next.y);
    pinch = next;
  }
  function panDrag(event) {
    const [from, start] = [event.clientX, view.start];
    return { still: true, move: (_, next) => moveView(start - (next.clientX - from) / view.scale) };
  }

  const commit = (kind) => {
    if (draft) editTrack(draft.light, draft.track, kind);
  };
  /** A drag whose result is worked out anew from the track as it was. */
  const shape = (track, make) => ({
    move: (place, event) => {
      const next = make(place, event);
      draft = next && next !== track ? { light: track.light, track: next } : null;
    },
    end: () => commit(),
  });

  function dragFor(track, from, event) {
    if (tool === "select") return selectDrag(track, from, event);
    if (tool === "erase") return eraseDrag(track, from);
    if (tool === "pick") return pickDrag(track);
    if (from.row === EFFECTS_ROW) return effectDrag(track, from);
    if (from.row === track.rows.length) return levelDrag(track, from);
    const [start, end] = cell(from.time);
    const boxTo = (place) => {
      const [a, b] = cell(place.time);
      return { start: Math.min(start, a), end: Math.max(end, b), top: Math.min(from.segment, place.segment), bottom: Math.max(from.segment, place.segment) };
    };
    switch (tool) {
      case "brush": return strokeDrag(track, from, options.color);
      case "box": return shape(track, (place) => paintBox(track, boxTo(place), options.color));
      case "gradient": return shape(track, (place) => gradientBox(track, boxTo(place), options.color, options.second, options.along));
      case "sweep": return shape(track, (place) => sweepLine(track, { row: from.segment, time: start }, { row: place.segment, time: cell(place.time)[0] },
        Math.max(1, Math.round(options.sweep * beatGap())), options.color, duration));
      case "fill": {
        const filled = fillFrom(track, from.segment, from.time, options.color, duration);
        return { end: () => editTrack(track.light, filled) };
      }
    }
  }

  /** Paint along the way of the finger, however few places on it the browser reports. */
  function strokeDrag(track, from, color) {
    let [next, last] = [track, from];
    return {
      move(place) {
        const steps = Math.abs(place.segment - last.segment) + 1;
        const across = (place.time - last.time) / steps;
        const { rows } = next;
        const painted = [...rows];
        for (let n = 0; n < steps; n++) {
          const middle = last.segment + Math.sign(place.segment - last.segment) * n;
          const times = [last.time + across * n, last.time + across * (n + 1)];
          const [start, end] = [cell(Math.min(...times))[0], cell(Math.max(...times))[1]];
          const top = middle - ((options.size - 1) >> 1);
          for (let row = Math.max(0, top); row < Math.min(rows.length, top + options.size); row++) painted[row] = paintSpan(painted[row], start, end, color);
        }
        next = { ...next, rows: painted };
        last = place;
        draft = { light: track.light, track: next };
      },
      end: () => commit(),
    };
  }

  function eraseDrag(track, from) {
    if (0 <= from.row && from.row < track.rows.length) return strokeDrag(track, from, null);
    let next = track;
    let last = from.time;
    return {
      move(place) {
        const [start, end] = [cell(Math.min(last, place.time))[0], cell(Math.max(last, place.time))[1]];
        last = place.time;
        if (from.row === EFFECTS_ROW) next = { ...next, effects: next.effects.filter((each) => each.end <= start || each.start >= end) };
        else next = clearBox(next, { start, end, top: from.row, bottom: from.row });
        draft = { light: track.light, track: next };
      },
      end: () => commit(),
    };
  }

  const pickDrag = (track) => ({
    move(place) {
      if (place.row >= 0 && place.row < track.rows.length) setColor(lookAt(track, place.time).colors[place.row]);
    },
    end: () => chooseTool(toolBefore),
  });

  // Effects

  const effectNear = (track, place) => track.effects.find((each) => xOf(each.start) - 2 <= place.x && place.x < xOf(each.end) + 2);
  const chosenEffect = () => (chosen ? trackOf(chosen.light)?.effects.find((each) => each.start === chosen.start) ?? null : null);
  const endNear = (span, place) => {
    const [start, end] = [xOf(span.start), xOf(span.end)];
    const edge = Math.min(EDGE, (end - start) / 4);
    return Math.abs(place.x - end) <= edge ? "end" : Math.abs(place.x - start) <= edge ? "start" : null;
  };

  function effectDrag(track, from) {
    const effect = effectNear(track, from);
    let result = null;
    const finish = {
      end() {
        commit();
        chosen = result && { light: track.light, start: result.start };
        selection = null;
        if (!offers.has(track.light)) askOffers(track.light);
        syncPanel();
      },
    };
    const put = (next, others) => {
      result = next;
      draft = { light: track.light, track: { ...track, effects: putEffect(others, next) } };
    };
    if (!effect) {
      const [start, end] = cell(from.time);
      const like = track.effects.findLast?.((each) => each.start < start) ?? defaultEffect(track.light);
      return { ...finish, move(place) {
        const [a, b] = cell(place.time);
        put({ ...like, start: Math.min(start, a), end: Math.max(end, b) }, track.effects);
      } };
    }
    result = effect;
    const others = track.effects.filter((each) => each !== effect);
    const edge = endNear(effect, from);
    let moved = false;
    return { ...finish, move(place) {
      moved ||= Math.abs(place.x - from.x) > 3;
      if (!moved) return;
      if (edge === "end") put({ ...effect, end: Math.max(effect.start + 1, snapTo(lines, place.time)) }, others);
      else if (edge === "start") put({ ...effect, start: Math.min(effect.end - 1, snapTo(lines, place.time)) }, others);
      else {
        const length = effect.end - effect.start;
        const start = clamp(snapTo(lines, effect.start + place.time - from.time), 0, duration - length);
        put({ ...effect, start, end: start + length }, others);
      }
    } };
  }

  const blankEffect = { name: null, speed: null, colors: null, motion: null, kelvin: null };
  const defaultEffect = (light) => {
    const pattern = offers.get(light)?.patterns?.[0];
    return pattern ? { ...blankEffect, kind: "pattern", name: pattern.name, speed: pattern.speed } : { ...blankEffect, kind: "white", kelvin: 4000 };
  };

  // Brightness

  function pointNear(track, place) {
    const { levels } = layout(track);
    const away = ([time, level]) => Math.hypot(xOf(time) - place.x, levelY(levels, level) - place.y);
    const near = track.brightness.filter((point) => away(point) < 10);
    return near.sort((a, b) => away(a) - away(b))[0] ?? null;
  }

  function levelDrag(track, from) {
    const point = pointNear(track, from);
    if (point) {
      const others = track.brightness.filter((each) => each !== point);
      let moved = false;
      return { ...shape(track, null), move(place) {
        moved ||= Math.hypot(place.x - from.x, place.y - from.y) > 3;
        if (!moved) return;
        const time = Math.abs(place.x - from.x) < 4 ? point[0] : clamp(snapTo(lines, place.time), 0, duration);
        draft = { light: track.light, track: { ...track, brightness: putPoint(others, time, place.level) } };
      } };
    }
    let points = track.brightness;
    let last = null;
    return { ...shape(track, null), move(place) { // draws a line, with a point on each line of the grid that it crosses
      const time = clamp(snapTo(lines, place.time), 0, duration);
      if (last !== null && time !== last) {
        const [low, high] = [Math.min(time, last), Math.max(time, last)];
        points = points.filter(([each]) => each <= low || each >= high);
      }
      points = putPoint(points, time, place.level);
      last = time;
      draft = { light: track.light, track: { ...track, brightness: points } };
    } };
  }

  // Selecting

  const inSelection = (track, place) => selection?.light === track.light && place.row >= selection.top && place.row <= selection.bottom
    && place.x >= xOf(selection.start) - EDGE / 2 && place.x <= xOf(selection.end) + EDGE / 2;

  function selectDrag(track, from) {
    if (inSelection(track, from)) return moveDrag(track, from);
    const [start, end] = cell(from.time);
    let moved = false;
    selection = chosen = null;
    return {
      move(place) {
        moved ||= Math.hypot(place.x - from.x, place.y - from.y) > 3;
        if (!moved) return;
        const [a, b] = cell(place.time);
        selection = { light: track.light, start: Math.min(start, a), end: Math.max(end, b), top: Math.min(from.row, place.row), bottom: Math.max(from.row, place.row) };
      },
      end() {
        if (!moved && from.row === EFFECTS_ROW) {
          const effect = effectNear(track, from);
          chosen = effect ? { light: track.light, start: effect.start } : null;
          if (chosen && !offers.has(track.light)) askOffers(track.light);
        }
        syncPanel();
      },
    };
  }

  function moveDrag(track, from) {
    const before = selection;
    const copy = copyBox(track, before);
    const length = before.end - before.start;
    const lanes = before.top === EFFECTS_ROW || before.bottom === track.rows.length;
    const edge = endNear(before, from);
    let moved = false;
    const cancel = () => (selection = before);
    return {
      cancel,
      move(place, event) {
        moved ||= Math.hypot(place.x - from.x, place.y - from.y) > 3;
        if (!moved) return;
        if (edge) {
          const at = clamp(snapTo(lines, place.time), 0, duration);
          const [start, end] = edge === "end" ? [before.start, Math.max(before.start + 1, at)] : [Math.min(before.end - 1, at), before.end];
          draft = { light: track.light, track: pasteCopy(clearBox(track, before), stretchCopy(copy, end - start), start, 0, duration) };
          selection = { ...before, start, end };
          return;
        }
        const start = clamp(snapTo(lines, before.start + place.time - from.time), 0, duration - length);
        const down = lanes ? 0 : clamp(place.segment - from.segment, -before.top, track.rows.length - 1 - before.bottom);
        draft = { light: track.light, track: pasteCopy(event.altKey ? track : clearBox(track, before), copy, start, down, duration) };
        selection = { ...before, start, end: start + length, top: before.top + down, bottom: before.bottom + down };
      },
      end: () => {
        commit();
        syncPanel();
      },
    };
  }

  function cursorAt(track, place) {
    if (tool === "select" && inSelection(track, place)) return endNear(selection, place) ? "ew-resize" : "move";
    if (tool !== "select" && tool !== "erase" && tool !== "pick") {
      if (place.row === EFFECTS_ROW) {
        const effect = effectNear(track, place);
        return !effect ? "copy" : endNear(effect, place) ? "ew-resize" : "grab";
      }
      if (place.row === track.rows.length) return pointNear(track, place) ? "grab" : "crosshair";
    }
    return "crosshair";
  }

  // What can be done with a selection

  /** Change what is selected, and keep it selected. `make` gets its track and a copy of it. */
  function withSelection(make) {
    const track = selection && trackOf(selection.light);
    if (!track) return toast("Select something first, with the Select tool.");
    editTrack(track.light, make(track, copyBox(track, selection)));
  }
  const replaceSelection = (change) => withSelection((track, copy) => pasteCopy(track, change(copy), selection.start, 0, duration));
  const copy = () => withSelection((track, taken) => {
    copied = taken;
    syncPanel();
    return track;
  });
  const remove = () => {
    const effect = !selection && chosenEffect();
    if (effect) {
      const track = trackOf(chosen.light);
      editTrack(track.light, { ...track, effects: track.effects.filter((each) => each !== effect) });
    } else withSelection((track) => clearBox(track, selection));
  };
  const cut = () => {
    copy();
    if (selection) remove();
  };

  function paste(time = Math.round(now())) {
    const track = trackOf(active);
    if (!copied || !track) return toast(copied ? "Add a light first." : "Copy something first.");
    editTrack(track.light, pasteCopy(track, copied, time, 0, duration));
    const count = track.rows.length;
    const top = copied.effects ? EFFECTS_ROW : copied.rows.length ? Math.min(copied.top, count - 1) : count;
    const bottom = copied.points ? count : copied.rows.length ? Math.min(count - 1, copied.top + copied.rows.length - 1) : EFFECTS_ROW;
    selection = { light: track.light, start: time, end: Math.min(duration, time + copied.length), top, bottom };
    syncPanel();
    draw();
  }

  /** Once more, right after itself. */
  function duplicate() {
    if (!selection) return toast("Select something first, with the Select tool.");
    const { end } = selection;
    if (end >= duration) return toast("The song ends here.");
    withSelection((track, taken) => pasteCopy(track, taken, end, 0, duration));
    selection = { ...selection, start: end, end: Math.min(duration, end + selection.end - selection.start) };
    draw();
  }

  function repeat() {
    if (!beats.length) return toast("Repeating needs beats. Set a tempo under Song settings.");
    withSelection((track, taken) => repeatCopy(track, taken, repeatTimes(beats, selection.start, options.repeat, duration), duration));
  }

  function pulse() {
    if (!beats.length) return toast("A pulse needs beats. Set a tempo under Song settings.");
    withSelection((track) => ({ ...track, brightness: putPoints(track.brightness, selection.start, selection.end,
      pulsePoints(beats, selection.start, selection.end, options.bright, options.dim)) }));
  }

  function selectAll() {
    const track = trackOf(active);
    if (!track) return;
    selection = { light: track.light, start: 0, end: duration, top: EFFECTS_ROW, bottom: track.rows.length };
    chosen = null;
    chooseTool("select");
    draw();
  }

  // The tracks on the page

  const rows = new Map(); // by address
  const list = h("div", { class: "tracks" });

  function trackRow(light) {
    const row = { light, surface: surface(100, "Timeline"), strip: h("div", { class: "strip small-strip", "aria-hidden": "true" }) };
    row.name = h("h2");
    row.status = h("span", { class: "quiet small", role: "status" });
    row.warning = h("button", { type: "button", class: "warn small plain", hidden: true, onclick: () => {
      const { fast, flashes } = warnings.get(light);
      const found = [...flashes, ...fast].sort((a, b) => a[0] - b[0]);
      const next = found.find(([start]) => start > now() + 1) ?? found[0]; // one after another
      seek(next[0]);
      moveView(next[0] - width / 3 / view.scale);
    } });
    const change = (values, kind) => editTrack(light, { ...trackOf(light), ...values }, `${kind} ${light}`);
    row.delay = slider({
      label: "Light timing", min: -300, max: 600, step: 10, value: 0, onchange: (delay) => change({ delay }, "delay"),
      format: (n) => (n === 0 ? "On time" : `${Math.abs(n)} ms ${n > 0 ? "later" : "earlier"}`),
    });
    row.background = h("input", { type: "color", oninput: () => change({ background: row.background.value }, "background") });
    const settings = h("div", { class: "track-settings", hidden: true }, row.delay.el,
      h("label", { class: "row" }, h("span", {}, "Colour where nothing is painted"), row.background),
      h("div", { class: "tools" }, h("button", { type: "button", onclick: () => {
        edit({ ...edits.now, tracks: tracks().filter((track) => track.light !== light) });
        toast("Removed from this show. Undo brings it back.");
      } }, "Remove this light")));
    const more = h("button", { type: "button", class: "small", "aria-expanded": "false", onclick: () => {
      settings.hidden = !settings.hidden;
      more.setAttribute("aria-expanded", String(!settings.hidden));
    } }, "Settings");
    row.el = h("section", { class: "track" },
      h("div", { class: "track-head" }, row.name, row.status, row.warning, more), row.strip, settings, row.surface.canvas);
    handle(row);
    return row;
  }

  function syncTracks() {
    const wanted = tracks().map((track) => track.light);
    for (const light of rows.keys()) if (!wanted.includes(light)) rows.delete(light);
    for (const track of tracks()) {
      if (!rows.has(track.light)) rows.set(track.light, trackRow(track.light));
      const row = rows.get(track.light);
      row.name.textContent = lightTitle(track.name);
      row.surface.canvas.style.height = `${layout(track).height}px`;
      row.surface.canvas.setAttribute("aria-label", `Timeline of ${lightTitle(track.name)}`);
      row.delay.set(track.delay);
      row.background.value = track.background;
      const { fast = [], flashes = [] } = warnings.get(track.light) ?? {};
      row.warning.hidden = !fast.length && !flashes.length;
      const count = (found, what) => (found.length ? [`${found.length} ${found.length === 1 ? "part" : "parts"} ${what}`] : []);
      row.warning.textContent = [...count(flashes, flashLimit ? "held back for flashing too fast" : "flashing dangerously fast"), ...count(fast, "too fast for the light")].join(", ");
    }
    const elements = wanted.map((light) => rows.get(light).el);
    if (elements.length !== list.children.length || elements.some((el, at) => list.children[at] !== el)) list.replaceChildren(...elements);
    empty.hidden = wanted.length > 0;
    syncStatus();
  }

  function syncStatus() {
    for (const [light, row] of rows) {
      const problem = follow.problem ?? follow.status[light];
      const text = !options.lights || !follow.used ? "" : problem ? problem : light in follow.status ? "Following" : "Connecting…";
      row.status.className = problem && text ? "bad small" : "quiet small";
      if (row.status.textContent !== text) row.status.textContent = text;
    }
  }

  // Adding lights

  const empty = h("p", { class: "quiet" }, "Add a light to start painting. You can add several, each with its own track.");
  const nearby = h("div", { class: "tools" });
  const adding = h("p", { class: "quiet small", role: "status" });
  function offerLights(found) {
    const free = found.filter((light) => !trackOf(light.address));
    nearby.replaceChildren(...free.map((light) => h("button", { type: "button", onclick: () => addLight(light) }, `Add ${lightTitle(light.name)}`)));
    return free.length;
  }
  const lastUsed = memory.get("last", null);
  const search = h("button", { type: "button", onclick: async () => {
    search.disabled = true;
    adding.textContent = "Looking for lights nearby…";
    try {
      const count = offerLights(await api("/lights"));
      adding.textContent = count ? "" : "No other lights found. Check that they have power and are not open in the Govee app.";
    } catch (error) {
      adding.textContent = error.message;
    } finally {
      search.disabled = false;
    }
  } }, "Find lights");
  async function addLight({ address, name }) {
    nearby.replaceChildren();
    adding.textContent = `Connecting to ${lightTitle(name)}. This can take a few seconds…`;
    try {
      const light = await api(lightPath(address));
      if (!here || trackOf(light.address)) return;
      const segments = light.capabilities.includes("segment_rgb") ? Math.max(1, light.segment_count) : 1;
      adding.textContent = "";
      active = light.address;
      edit({ ...edits.now, tracks: [...tracks(), {
        light: light.address, name: light.name, model: light.model, segments, delay: 0, background: "#000000",
        rows: Array.from({ length: segments }, () => []), effects: [], brightness: [],
      }] });
    } catch (error) {
      adding.textContent = error.message;
      offerLights([{ address, name }]);
    }
  }

  // The panel beside the timeline, which shows what the tool, selection or effect needs

  const toolButtons = new Map(TOOLS.map(([name, label, key]) => [name, h("button", {
    type: "button", "aria-pressed": "false", title: `${label} (${key})`, "aria-keyshortcuts": key, onclick: () => chooseTool(name),
  }, label)]));
  const hint = h("p", { class: "quiet small" });
  function chooseTool(name) {
    if (name !== tool) toolBefore = tool === "pick" ? toolBefore : tool;
    tool = name;
    syncPanel();
  }

  const picker = colorPicker((color) => {
    options.color = color;
    keep();
  });
  function setColor(color) {
    options.color = color;
    picker.set(color);
    keep();
  }
  picker.set(options.color);
  const dark = h("button", { type: "button", onclick: () => setColor("#000000") }, "Off (black)");
  const second = h("input", { type: "color", value: options.second, oninput: () => {
    options.second = second.value;
    keep();
  } });
  const swap = h("button", { type: "button", onclick: () => {
    second.value = options.color;
    const next = options.second;
    options.second = options.color;
    setColor(next);
  } }, "Swap");
  const size = slider({ label: "Brush size", min: 1, max: 15, value: options.size, format: (n) => `${n} segment${n === 1 ? "" : "s"}`, onchange: (n) => {
    options.size = n;
    keep();
  } });
  const chooseOption = (key, pairs, onchoose) => {
    const names = new Map(pairs);
    const each = choices([...names.keys()], (value) => names.get(value), (value) => {
      options[key] = value;
      each.set(value);
      keep();
      onchoose?.();
    });
    each.set(options[key]);
    return each;
  };
  const beatChoices = [[0.25, "¼ beat"], [0.5, "½ beat"], [1, "1 beat"], [2, "2 beats"], [4, "4 beats"], [8, "8 beats"]];
  const sweepLength = chooseOption("sweep", beatChoices);
  const direction = chooseOption("along", [[false, "Over time"], [true, "Along the light"]]);
  const sections = {
    size: size.el,
    sweep: h("div", {}, h("h2", {}, "Each segment lights for"), sweepLength.el),
    gradient: h("div", { class: "stack" }, h("div", { class: "row" }, h("label", { class: "row" }, h("span", {}, "To colour"), second), swap), direction.el),
    color: h("div", { class: "stack" }, picker.el, h("div", { class: "tools" }, dark)),
  };

  const act = (label, onclick, key) => h("button", { type: "button", title: key && `${label} (${key})`, onclick }, label);
  const pasteButton = act("Paste at the playhead", () => paste(), "Ctrl+V");
  const repeatEvery = chooseOption("repeat", [[1, "1 beat"], [2, "2 beats"], [4, "1 bar"], [8, "2 bars"], [16, "4 bars"], [32, "8 bars"]]);
  const pulseBright = slider({ label: "On the beat", min: 2, max: 100, value: options.bright, format: (n) => `${n}%`, onchange: (n) => {
    options.bright = n;
    if (options.dim >= n) pulseDim.set((options.dim = n - 1));
    keep();
  } });
  const pulseDim = slider({ label: "Between beats", min: 1, max: 99, value: options.dim, format: (n) => `${n}%`, onchange: (n) => {
    options.dim = n;
    if (options.bright <= n) pulseBright.set((options.bright = n + 1));
    keep();
  } });
  const selectionNote = h("p", { class: "quiet small" });
  const selectionSection = h("div", { class: "stack" }, h("h2", {}, "Selection"), selectionNote,
    h("div", { class: "tools" }, act("Copy", copy, "Ctrl+C"), act("Cut", cut, "Ctrl+X"), act("Duplicate", duplicate, "Ctrl+D"), act("Delete", remove, "Delete")),
    h("div", { class: "tools" }, act("Mirror", () => replaceSelection(mirrorCopy)), act("Reverse", () => replaceSelection(reverseCopy)),
      act("Recolour", () => replaceSelection((taken) => recolorCopy(taken, options.color)))),
    h("details", {}, h("summary", {}, "Repeat until the end"), h("div", { class: "stack" }, h("p", { class: "quiet small" }, "Every"), repeatEvery.el, h("div", {}, act("Repeat", repeat)))),
    h("details", {}, h("summary", {}, "Pulse its brightness"), h("div", { class: "stack" }, pulseBright.el, pulseDim.el, h("div", {}, act("Pulse on the beat", pulse)))));

  const effectSection = h("div", { class: "stack" });
  let effectShown = null; // what the section was last built for
  let ownEdit = false; // whether the section itself is making a change, which it already shows
  let sceneFilter = "";
  let strokes = 0; // on the cells of a painting, each of which can be undone
  let leaveCells = null;
  function syncEffect() {
    const effect = chosenEffect();
    effectSection.hidden = !effect;
    const offer = effect && offers.get(chosen.light);
    const { start, end, ...rest } = effect ?? {};
    const key = effect && JSON.stringify([chosen.light, rest, offer?.loading, offer?.problem, Boolean(offer)]);
    if (ownEdit) effectShown = key;
    if (key === effectShown) return;
    effectShown = key;
    const scrolled = effectSection.querySelector(".scrolling")?.scrollTop ?? 0;
    leaveCells?.();
    leaveCells = null;
    if (effect) effectSection.replaceChildren(h("h2", {}, "Effect"), ...effectControls(effect, offer),
      h("div", { class: "tools" }, act("Delete effect", () => {
        selection = null;
        remove();
      }, "Delete")));
    const scrolling = effectSection.querySelector(".scrolling");
    if (scrolling) scrolling.scrollTop = scrolled;
  }

  /** Change the chosen effect. `kind` is for a control that already shows its change, so that it stays under the finger. */
  function setEffect(values, kind = null) {
    const effect = chosenEffect();
    const track = effect && trackOf(chosen.light);
    if (!track) return;
    ownEdit = kind !== null;
    editTrack(track.light, { ...track, effects: track.effects.map((each) => (each === effect ? { ...each, ...values } : each)) }, kind);
    ownEdit = false;
  }

  function effectControls(effect, offer) {
    if (!offer || offer.loading) return [h("div", { class: "scanning" }), h("p", { class: "quiet small", role: "status" }, "Asking the light what it can do…")];
    if (offer.problem) return [h("p", { class: "bad small" }, offer.problem), h("div", {}, act("Try again", () => askOffers(chosen.light)))];
    const starts = {
      pattern: offer.patterns.length && (() => ({ name: offer.patterns[0].name, speed: offer.patterns[0].speed })),
      scene: offer.scenes.length && (() => ({ name: offer.scenes[0] })),
      painting: offer.light_count && (() => ({
        colors: Array.from({ length: offer.light_count }, (_, at) => hexOf((at / offer.light_count) * 360, 100)), motion: offer.motions[0], speed: 40,
      })),
      white: offer.kelvin_range && (() => ({ kelvin: clamp(4000, ...offer.kelvin_range) })),
    };
    const kinds = choices(Object.keys(starts).filter((kind) => starts[kind]), (kind) => EFFECT_NAMES[kind], (kind) => {
      if (kind !== chosenEffect()?.kind) setEffect({ ...blankEffect, kind, ...starts[kind]() });
    });
    kinds.set(effect.kind);
    const speed = (low, high, value) => slider({ label: "Speed", min: low, max: high, value, onchange: (n) => setEffect({ speed: n }, `speed ${effect.start}`) }).el;
    const names = (all, onchoose) => {
      const found = choices(all, String, onchoose);
      found.set(effect.name);
      found.el.classList.add("scrolling");
      return found.el;
    };
    if (effect.kind === "pattern") {
      const pattern = offer.patterns.find((each) => each.name === effect.name);
      return [kinds.el, names(offer.patterns.map((each) => each.name), (name) => setEffect({ name, speed: offer.patterns.find((each) => each.name === name).speed })),
        h("div", { class: "tools" }, act(effect.name.startsWith("Surprise") ? `${effect.name}: another` : "Surprise me", () => setEffect({ name: `Surprise ${Math.floor(Math.random() * 100_000)}`, speed: null })),
          ...(pattern?.motion ? [act("Change its colours", () => setEffect({ ...blankEffect, kind: "painting", colors: [...pattern.colors], motion: pattern.motion, speed: chosenEffect().speed ?? pattern.speed }))] : [])),
        ...(pattern?.motion ? [speed(0, 100, effect.speed ?? pattern.speed)] : [])];
    }
    if (effect.kind === "scene") {
      const speeds = offer.scene_speeds[effect.name];
      const found = names(offer.scenes, (name) => setEffect({ name, speed: null }));
      const filter = () => {
        sceneFilter = search.value;
        const wanted = sceneFilter.trim().toLowerCase();
        for (const button of found.children) button.hidden = !button.textContent.toLowerCase().includes(wanted);
      };
      const search = h("input", { type: "search", placeholder: `Search ${offer.scenes.length} scenes`, "aria-label": "Search scenes", value: sceneFilter, oninput: filter });
      filter();
      return [kinds.el, search, found, ...(speeds ? [speed(speeds.low, speeds.high, effect.speed ?? speeds.default ?? speeds.low)] : [])];
    }
    if (effect.kind === "white") {
      const white = kelvinSlider(...offer.kelvin_range, (kelvin) => setEffect({ kelvin }, `kelvin ${effect.start}`));
      white.set(effect.kelvin);
      return [kinds.el, white.el];
    }
    const cells = cellPainter(effect.colors, () => options.color, () => setEffect({ colors: [...cells.colors] }, `cells ${++strokes}`));
    leaveCells = cells.leave;
    const moves = choices(offer.motions, sentence, (motion) => {
      moves.set(motion);
      setEffect({ motion }, `motion ${++strokes}`);
    });
    moves.set(effect.motion);
    return [kinds.el, h("p", { class: "quiet small" }, "Paint each light in the colour chosen above."), cells.el, moves.el, speed(0, 100, effect.speed)];
  }

  // Settings of the song

  const gridEdit = (values, kind) => edit({ ...edits.now, grid: { ...edits.now.grid, ...values } }, kind);
  const shift = slider({ label: "Move the beats", min: -500, max: 500, step: 5, value: 0, format: (n) => `${n > 0 ? "+" : ""}${n} ms`, onchange: (n) => gridEdit({ shift: n }, "shift") });
  const firstBeat = choices([0, 1, 2, 3], (n) => String(n + 1), (n) => gridEdit({ bar: n }));
  const tempo = h("input", { type: "text", inputmode: "decimal", placeholder: "As found", "aria-label": "Tempo in beats a minute", onchange: () => {
    const typed = tempo.value.trim().replace(",", ".");
    const bpm = typed ? Number(typed) : null;
    if (bpm !== null && !(bpm >= 20 && bpm <= 400)) {
      toast("A tempo is from 20 to 400 beats a minute. Leave it empty to use the beats that were found.");
      tempo.value = edits.now.grid.bpm ?? "";
    } else gridEdit({ bpm });
  } });
  const align = act("A beat is at the playhead", () => {
    const nearest = beats.length ? snapTo(beats, now()) : 0;
    gridEdit({ shift: clamp(Math.round(edits.now.grid.shift + now() - nearest), -60_000, 60_000) });
  });
  const late = slider({ label: "Sound arrives late by", min: 0, max: 500, step: 10, value: options.late, format: (n) => `${n} ms`, onchange: (n) => {
    options.late = n;
    keep();
    touch();
  } });
  const flashWarning = h("p", { class: "warn small", role: "alert", hidden: true },
    "Your lights may now flash more than three times a second, which can trigger seizures in people with photosensitive epilepsy.");
  const fast = h("input", { type: "checkbox", onchange: () => {
    flashLimit = !fast.checked;
    flashWarning.hidden = flashLimit;
    syncTracks();
    touch();
  } });
  const songNote = h("p", { class: "quiet small", role: "status" }, "Finding the beats…");
  const songSection = h("details", {}, h("summary", {}, "Song settings"), h("div", { class: "stack" }, songNote, shift.el, h("div", {}, align),
    h("div", {}, h("h2", {}, "Bars start on beat"), firstBeat.el),
    h("label", { class: "row" }, h("span", {}, "Even tempo"), h("span", { class: "tempo" }, tempo)),
    late.el, h("p", { class: "quiet small" }, "For wireless speakers or headphones on this device. It only affects the lights while you edit."),
    h("label", { class: "check" }, fast, "Allow more than three flashes a second"), flashWarning,
    h("div", {}, act("Delete this show", async () => {
      if (!confirm(`Delete the timed show for ${songTitle(song)}? This cannot be undone. The song stays.`)) return;
      if (!(await saver.all())) return toast("The show could not be saved, so it was not deleted either.");
      try {
        await api(`/show?${where}&revision=${revision}`, {}, "DELETE");
        saver.stopped = true;
        location.hash = back().getAttribute("href");
      } catch (error) {
        toast(error.message);
      }
    }))));

  function syncPanel() {
    toolButtons.forEach((button, name) => button.setAttribute("aria-pressed", String(name === tool)));
    hint.textContent = TOOLS.find(([name]) => name === tool)[3];
    sections.size.hidden = tool !== "brush" && tool !== "erase";
    sections.sweep.hidden = tool !== "sweep";
    sections.gradient.hidden = tool !== "gradient";
    sections.color.hidden = tool === "erase" || (tool === "select" && !selection && chosenEffect()?.kind !== "painting");
    selectionSection.hidden = !selection;
    if (selection) selectionNote.textContent = `${timeText(selection.start)} to ${timeText(selection.end)}`;
    pasteButton.hidden = !copied;
    syncEffect();
    const { grid } = edits.now;
    shift.set(clamp(grid.shift, -500, 500));
    firstBeat.set(grid.bar);
    if (document.activeElement !== tempo) tempo.value = grid.bpm ?? "";
  }

  // The bar above the timeline

  const playButton = h("button", { type: "button", class: "main play", title: "Play or pause (Space)", onclick: play }, "Play");
  const clock = h("output", { class: "clock" });
  const readout = h("span", { class: "quiet small readout" });
  const loopButton = h("button", { type: "button", "aria-pressed": "false", title: "Repeat the selection, or the whole song (L)", onclick: () => {
    loop = !loop;
    loopButton.setAttribute("aria-pressed", String(loop));
    draw();
  } }, "Loop");
  const snap = h("select", { "aria-label": "Snap to", onchange: () => {
    options.snap = Number(snap.value);
    keep();
    layGrid();
    draw();
  } }, ...SNAPS.map(([value, label]) => h("option", { value }, `Snap: ${label}`)));
  snap.value = String(options.snap);
  const undo = h("button", { type: "button", title: "Undo (Ctrl+Z)", onclick: () => step(true) }, "Undo");
  const redo = h("button", { type: "button", title: "Redo (Ctrl+Shift+Z)", onclick: () => step(false) }, "Redo");
  const lightsSwitch = toggle("Lights follow while editing", (on) => {
    options.lights = on;
    keep();
    if (on) touch();
    else letGo();
    syncStatus();
  });
  lightsSwitch.set(options.lights);

  ruler.canvas.addEventListener("pointerdown", (event) => {
    if (event.button !== 0) return;
    event.preventDefault();
    ruler.canvas.setPointerCapture?.(event.pointerId);
    const whole = event.offsetY < OVERVIEW;
    const go = ({ clientX }) => {
      const x = clientX - ruler.canvas.getBoundingClientRect().left;
      if (whole) moveView(x / fit() - width / view.scale / 2);
      else seek(view.start + x / view.scale);
    };
    drag = { still: true };
    go(event);
    const done = () => {
      drag = null;
      ruler.canvas.removeEventListener("pointermove", go);
      ruler.canvas.removeEventListener("pointerup", done);
      ruler.canvas.removeEventListener("pointercancel", done);
    };
    ruler.canvas.addEventListener("pointermove", go);
    ruler.canvas.addEventListener("pointerup", done);
    ruler.canvas.addEventListener("pointercancel", done);
  });

  // Keys

  const jump = (direction) => {
    const list = lines.length ? lines : [now() - 100, now() + 100];
    const next = direction > 0 ? list.find((time) => time > now() + 5) : list.findLast?.((time) => time < now() - 5);
    if (next !== undefined) seek(next);
    const x = xOf(next ?? now());
    if (x < 0 || x > width) moveView((next ?? now()) - width / 2 / view.scale);
  };
  const KEYS = {
    " ": play, Delete: remove, Backspace: remove, ArrowLeft: () => jump(-1), ArrowRight: () => jump(1),
    Home: () => { seek(0); moveView(0); }, End: () => { seek(duration); moveView(duration); },
    "+": () => zoom(1.5), "=": () => zoom(1.5), "-": () => zoom(1 / 1.5), l: () => loopButton.click(),
    "[": () => size.set((options.size = Math.max(1, options.size - 1))), "]": () => size.set((options.size = Math.min(15, options.size + 1))),
    Escape: () => {
      drag?.cancel?.();
      if (!drag) selection = chosen = null;
      drag = draft = null;
      syncPanel();
      draw();
    },
    ...Object.fromEntries(TOOLS.map(([name, , key]) => [key.toLowerCase(), () => chooseTool(name)])),
  };
  const COMMANDS = { z: () => step(true), y: () => step(false), c: copy, x: cut, v: () => paste(), d: duplicate, a: selectAll };
  listen(document, "keydown", (event) => {
    const target = event.target;
    const typing = target.closest?.("input:not([type=range], [type=checkbox], [type=color]), select, textarea");
    if (typing || event.altKey) return;
    if (event.ctrlKey || event.metaKey) {
      const key = event.key.toLowerCase();
      if (!COMMANDS[key]) return;
      if (key === "c" && String(getSelection() ?? "")) return; // text on the page
      event.preventDefault();
      if (key === "z" && event.shiftKey) step(false);
      else COMMANDS[key]();
      return;
    }
    if (event.key === " " && target.closest?.("input, summary, [role=switch]")) return; // which Space presses
    if (event.key.startsWith("Arrow") && target.closest?.("input")) return;
    const action = KEYS[event.key.length === 1 ? event.key.toLowerCase() : event.key];
    if (!action || (event.repeat && event.key === " ")) return;
    event.preventDefault();
    action();
  });

  // Putting it all on the page

  const timeline = h("div", { class: "timeline" }, h("div", { class: "ruler" }, ruler.canvas), list, empty,
    h("div", { class: "stack" }, h("div", { class: "tools" }, search, nearby), adding));
  const bar = h("div", { class: "show-bar" },
    h("div", { class: "tools" }, playButton, clock, loopButton, snap, undo, redo,
      h("button", { type: "button", "aria-label": "Zoom out", title: "Zoom out (-)", onclick: () => zoom(1 / 1.5) }, "−"),
      h("button", { type: "button", "aria-label": "Zoom in", title: "Zoom in (+)", onclick: () => zoom(1.5) }, "+"),
      h("button", { type: "button", onclick: () => moveView(0, fit()) }, "Whole song"),
      h("div", { class: "row" }, h("span", { class: "small" }, "Lights follow"), lightsSwitch.el), readout),
    h("div", { class: "tools", role: "group", "aria-label": "Tools" }, ...toolButtons.values()));
  const body = h("div", { class: "show-body" }, timeline,
    h("aside", { class: "stack", "aria-label": "Settings" }, hint, ...Object.values(sections), pasteButton, selectionSection, effectSection, songSection));
  open(songTitle(song), h("div", { class: "stack" },
    h("div", { class: "show-head" }, back(), heading(songTitle(song)), savedNote, h("button", { type: "button", onclick: playOnComputer }, "Play on the computer")),
    conflict, bar, body));

  const resize = () => {
    body.style.setProperty("--bar", `${bar.offsetHeight}px`); // what stays in view while the page scrolls goes below it
    const next = Math.floor(timeline.clientWidth);
    if (!next || next === width && view.scale) return;
    width = next;
    // At first, about twenty seconds, which is close enough to paint on beats
    moveView(view.start, view.scale || Math.max(fit(), width / 20_000));
  };
  const watch = new ResizeObserver(resize);
  watch.observe(timeline);
  cleanups.push(() => watch.disconnect());
  offerLights(lastUsed ? [lastUsed] : []);
  changed();
  resize();

  api(`/song/analysis?${where}`).then((found) => {
    analysis = found;
    songNote.textContent = found.beats.length ? `${found.beats.length} beats found.` : "No beats were found. Set a tempo to have lines to snap to.";
  }, (error) => (songNote.textContent = `${error.message} Set a tempo to have lines to snap to.`)).then(() => {
    if (here) changed();
  });

  return {
    wake: () => draw(),
    leave() {
      if (saver.waiting) saver.save();
      audio.pause();
      here = false;
      cancelAnimationFrame(frame);
      clearInterval(heartbeat);
      cleanups.forEach((each) => each());
      leaveCells?.();
      lettingGo = letGo();
      audio.removeAttribute("src"); // or it goes on loading
      audio.load();
    },
  };
}
