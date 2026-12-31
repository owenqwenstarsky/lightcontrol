"use strict";

// Small helpers

/** Make an element. Text is always set as text, so names from Bluetooth or files cannot add markup. */
function h(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value === undefined || value === null || value === false) continue;
    if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else if (key.startsWith("--")) node.style.setProperty(key, value);
    else node.setAttribute(key, value === true ? "" : value);
  }
  node.append(...children.filter((child) => child !== null && child !== undefined));
  return node;
}

const $ = (id) => document.getElementById(id);
const lightPath = (address) => `/lights/${encodeURIComponent(address)}`;
const metres = (distance) => (distance === null ? "distance unknown" : `about ${distance} m`);

/** "Govee_H617E_7736" as "H617E 7736", and "piano_keys" as "Piano keys". */
const lightTitle = (name) => name.replace(/^(govee|ihoment|gbk)_/i, "").replaceAll("_", " ");
const capital = (text) => text.charAt(0).toUpperCase() + text.slice(1);
const sentence = (slug) => capital(slug.replaceAll("_", " "));

/** Settings this browser remembers. Private windows may refuse to store them, which is fine. */
const memory = {
  get(key, otherwise) {
    try {
      return JSON.parse(localStorage.getItem(key)) ?? otherwise;
    } catch {
      return otherwise;
    }
  },
  set(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch {}
  },
};

let toastTimer;
function toast(message) {
  $("toast").textContent = message;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => ($("toast").textContent = ""), 6000);
}

/** GET, or POST when there is a body. Throws an Error whose message can be shown, with the `status` of the answer. */
async function api(path, body, method = "POST") {
  let reply;
  try {
    reply = await fetch(path, body === undefined ? {} : {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
  } catch {
    throw new Error("Cannot reach the server. Is it still running on the computer, and are you on the same network?");
  }
  const content = await reply.json().catch(() => null);
  if (reply.ok) return content;
  const detail = content?.detail;
  const message = Array.isArray(detail) ? detail.map((each) => each.msg).join("; ") : detail;
  throw Object.assign(new Error(message ? capital(message) : `The server answered with error ${reply.status}.`), { status: reply.status });
}

// Colour

const SWATCHES = [
  ["Red", "#ff0000"], ["Orange", "#ff7f00"], ["Peach", "#ff5f28"], ["Yellow", "#ffff00"],
  ["Green", "#00ff00"], ["Cyan", "#00ffff"], ["Blue", "#0000ff"], ["Purple", "#8000ff"],
  ["Lavender", "#a064ff"], ["Magenta", "#ff00ff"], ["Pink", "#ff69b4"], ["White", "#ffffff"],
];

/** Hue in degrees and saturation in percent, at full value: brightness is the light's own setting. */
function hexOf(hue, saturation) {
  const channel = (n) => {
    const k = (n + hue / 60) % 6;
    const value = 1 - (saturation / 100) * Math.max(0, Math.min(k, 4 - k, 1));
    return Math.round(value * 255).toString(16).padStart(2, "0");
  };
  return `#${channel(5)}${channel(3)}${channel(1)}`;
}

function hueOf(hex) {
  const [red, green, blue] = [1, 3, 5].map((at) => parseInt(hex.slice(at, at + 2), 16));
  const high = Math.max(red, green, blue);
  const spread = high - Math.min(red, green, blue);
  if (spread === 0) return [0, 0];
  const sixth =
    high === red ? ((green - blue) / spread + 6) % 6 : high === green ? (blue - red) / spread + 2 : (red - green) / spread + 4;
  return [Math.round(sixth * 60) % 360, Math.round((spread / high) * 100)];
}

/** Roughly how a white of this many kelvin looks on a screen. */
function kelvinHex(kelvin) {
  const t = Math.min(1, Math.max(0, (kelvin - 2000) / 7000));
  const mix = (from, to) => Math.round(from + (to - from) * t).toString(16).padStart(2, "0");
  return `#${mix(255, 205)}${mix(157, 222)}${mix(72, 255)}`;
}

// Controls

/** A labelled slider. `live` sends while dragging; otherwise only on letting go. */
function slider({ label, min, max, step = 1, value, format = String, track, live = true, onchange }) {
  const output = h("output");
  const input = h("input", { type: "range", min, max, step, "aria-label": label, "--track": track });
  const show = () => {
    output.textContent = format(Number(input.value));
    input.setAttribute("aria-valuetext", output.textContent);
  };
  const set = (next) => {
    input.value = next;
    show();
  };
  input.addEventListener("input", () => {
    show();
    if (live) onchange(Number(input.value));
  });
  if (!live) input.addEventListener("change", () => onchange(Number(input.value)));
  set(value);
  return { el: h("div", { class: "slider" }, h("div", { class: "row" }, h("span", {}, label), output), input), input, set };
}

function toggle(label, onchange) {
  const el = h("button", { type: "button", class: "switch", role: "switch", "aria-label": label, "aria-checked": "false" });
  const set = (on) => el.setAttribute("aria-checked", String(on));
  el.addEventListener("click", () => {
    const on = el.getAttribute("aria-checked") !== "true";
    set(on);
    onchange(on);
  });
  return { el, set };
}

/** Buttons of which one is chosen. `set` marks one without calling `onchoose`. */
function choices(names, format, onchoose) {
  const buttons = new Map(
    names.map((name) => [name, h("button", { type: "button", "aria-pressed": "false", onclick: () => onchoose(name) }, format(name))]),
  );
  const set = (chosen) => buttons.forEach((button, name) => button.setAttribute("aria-pressed", String(name === chosen)));
  return { el: h("div", { class: "choices" }, ...buttons.values()), buttons, set };
}

function swatches(onchoose, own) {
  const all = own ? [[own, null], ...SWATCHES] : SWATCHES;
  const buttons = all.map(([name, hex]) =>
    h("button", {
      type: "button", class: hex ? "swatch" : "swatch own", "aria-label": name, "aria-pressed": "false", title: name,
      "--shown": hex, onclick: () => onchoose(hex),
    }, hex ? "" : name),
  );
  const set = (hex) => buttons.forEach((button, at) => button.setAttribute("aria-pressed", String(all[at][1] === hex)));
  return { el: h("div", { class: "swatches" }, ...buttons), set };
}

function colorPicker(onchange) {
  let current = null;
  const choose = (hex) => {
    set(hex);
    onchange(hex);
  };
  const mixed = () => {
    const hex = hexOf(Number(hue.input.value), Number(saturation.input.value));
    show(hex);
    onchange(hex);
  };
  const presets = swatches(choose);
  const rainbow = [0, 60, 120, 180, 240, 300, 360].map((each) => hexOf(each % 360, 100)).join(", ");
  const hue = slider({
    label: "Hue", min: 0, max: 359, value: 0, format: (n) => `${n}°`, track: `linear-gradient(to right, ${rainbow})`, onchange: mixed,
  });
  const saturation = slider({ label: "Strength", min: 0, max: 100, value: 100, format: (n) => `${n}%`, onchange: mixed });
  const code = h("input", {
    type: "text", maxlength: 7, autocomplete: "off", autocapitalize: "off", spellcheck: "false", "aria-label": "Colour code",
    onchange: () => {
      const typed = code.value.trim().toLowerCase().replace(/^#?/, "#");
      if (/^#[0-9a-f]{6}$/.test(typed)) choose(typed);
      else {
        toast("A colour code is # and six digits or letters a to f, such as #a064ff.");
        code.value = current ?? "";
      }
    },
  });
  function show(hex) {
    current = hex;
    code.value = hex ?? "";
    presets.set(hex);
    saturation.input.style.setProperty("--track", `linear-gradient(to right, #ffffff, ${hexOf(Number(hue.input.value), 100)})`);
  }
  /** Follow the light. The sliders stay put if they already make this colour, since rounding could nudge them. */
  function set(hex) {
    if (hex && hex !== hexOf(Number(hue.input.value), Number(saturation.input.value))) {
      const [degrees, percent] = hueOf(hex);
      if (percent > 0) hue.set(degrees);
      saturation.set(percent);
    }
    show(hex);
  }
  set(null);
  const el = h("div", { class: "stack" }, presets.el, hue.el, saturation.el,
    h("label", { class: "row" }, h("span", {}, "Colour code"), h("span", {}, code)));
  return { el, set };
}

/**
 * A small moving picture of a pattern: every light in its colour. It shows the idea; the light's own timing differs.
 * Layered patterns only have a few colours to show, so they are spread out and stay still.
 */
function patternPicture(colors, motion) {
  const stops = colors.map((color, at) => `${color} ${(at / colors.length) * 100}% ${((at + 1) / colors.length) * 100}%`);
  const lights = `linear-gradient(to right, ${motion ? stops.join(", ") : [...colors, colors[0]].join(", ")})`;
  return h("span", { class: "picture", "aria-hidden": "true" }, h("i", { class: motion ?? "", "--lights": lights }));
}

/**
 * Lights to paint by dragging across them. `brush` says in which colour, and `onpaint` is called when the finger lifts.
 * It listens to the whole page, as the finger may lift anywhere, until `leave` is called.
 */
function cellPainter(colors, brush, onpaint) {
  let stroke = false;
  let changed = false;
  const cells = colors.map((_, at) => h("button", { type: "button", class: "cell", "data-at": at, onclick: (event) => {
    if (event.detail === 0) dab(at) && onpaint(); // from a keyboard; fingers and mice are handled below
  } }));
  function draw() {
    cells.forEach((cell, at) => {
      cell.style.setProperty("--shown", colors[at]);
      cell.setAttribute("aria-label", `Light ${at + 1}, ${colors[at] === "#000000" ? "off" : colors[at]}`);
    });
  }
  function dab(at) {
    if (colors[at] === brush()) return false;
    colors = colors.map((color, n) => (n === at ? brush() : color));
    draw();
    return true;
  }
  const under = (event) => document.elementFromPoint(event.clientX, event.clientY)?.closest?.("[data-at]");
  const el = h("div", {
    class: "cells",
    onpointerdown: (event) => {
      const cell = event.target.closest("[data-at]");
      if (!cell) return;
      stroke = true;
      changed = dab(Number(cell.dataset.at));
    },
    onpointermove: (event) => {
      const cell = stroke && under(event);
      if (cell && el.contains(cell)) changed = dab(Number(cell.dataset.at)) || changed;
    },
  }, ...cells);
  const lift = () => {
    if (!stroke) return;
    stroke = false;
    if (changed) onpaint();
  };
  addEventListener("pointerup", lift);
  addEventListener("pointercancel", lift);
  draw();
  return {
    el,
    get colors() { return colors; },
    get busy() { return stroke; },
    set(next) {
      colors = [...next];
      draw();
    },
    leave() {
      removeEventListener("pointerup", lift);
      removeEventListener("pointercancel", lift);
    },
  };
}

// Sending

/**
 * Sends one change at a time. A slider makes changes faster than Bluetooth can carry them, so while one is on its way
 * only the newest of each kind waits its turn.
 */
class Sender {
  constructor(onstate, onfail) {
    this.waiting = new Map();
    this.busy = false;
    this.onstate = onstate;
    this.onfail = onfail;
  }

  push(kind, path, body) {
    this.waiting.delete(kind);
    this.waiting.set(kind, [path, body]);
    if (!this.busy) this.run();
  }

  async run() {
    this.busy = true;
    let state = null;
    while (this.waiting.size) {
      const [kind, [path, body]] = this.waiting.entries().next().value;
      this.waiting.delete(kind);
      try {
        state = await api(path, body);
      } catch (error) {
        this.waiting.clear();
        this.busy = false;
        this.onfail(error);
        return;
      }
    }
    this.busy = false;
    this.onstate(state); // only now, so that controls do not jump back while being dragged
  }
}

// Pages. Each has an address after the #, so the phone's back gesture and reloading work.

let page = { leave() {}, wake() {} };

function route() {
  const [, kind, name] = location.hash.match(/^#\/(light|show)\/(.+)$/) ?? [];
  page.leave();
  $("toast").textContent = "";
  drawSongs = null;
  scrollTo(0, 0);
  page = !kind ? listPage() : (kind === "light" ? lightPage : showPage)(decodeURIComponent(name));
}

function open(title, ...children) {
  document.title = title;
  $("view").replaceChildren(...children);
  $("view").querySelector("h1")?.focus({ preventScroll: true });
}

const heading = (text) => h("h1", { tabindex: -1 }, text);

let found = null; // the last scan, kept so that going back shows it at once

function listPage() {
  let here = true;
  const button = h("button", { type: "button", onclick: scan }, "Scan");
  const progress = h("div", { class: "scanning", hidden: true });
  const status = h("p", { class: "quiet", role: "status" });
  const list = h("ul", { class: "lights" });
  $("view").className = "";
  open("Lights", h("div", { class: "stack" }, h("div", { class: "row" }, heading("Lights"), button), progress, status, list));

  function row(light, far) {
    return h("li", {}, h("a", { class: "light", href: `#/light/${encodeURIComponent(light.address)}` },
      h("span", {}, h("strong", {}, lightTitle(light.name)), h("span", { class: "quiet small" }, light.name)),
      h("span", { class: "far quiet small" }, far)));
  }

  function show() {
    const last = memory.get("last", null);
    const rows = (found ?? []).map((light) => row(light, metres(light.distance)));
    // The last light used is offered right away, without waiting for the scan.
    if (last && !found?.some((light) => light.address === last.address)) rows.push(row(last, "last used"));
    list.replaceChildren(...rows);
  }

  async function scan() {
    button.disabled = true;
    progress.hidden = false;
    status.className = "quiet";
    status.textContent = "Looking for lights nearby…";
    try {
      const lights = await api("/lights");
      found = lights;
      if (!here) return;
      status.textContent = lights.length
        ? "Nearest first. Distances are rough."
        : "No lights found. Check that they have power, are in range of the computer, and are not open in the Govee app.";
      show();
    } catch (error) {
      if (!here) return;
      status.className = "bad";
      status.textContent = error.message;
    } finally {
      button.disabled = false;
      progress.hidden = true;
    }
  }

  show();
  if (found) status.textContent = "Nearest first. Distances are rough.";
  else scan();
  return { leave: () => (here = false), wake() {} };
}

function lightPage(address) {
  let here = true;
  let shown = null; // the page's update function, once the light has answered
  $("view").className = "wide";

  const back = () => h("a", { class: "button back", href: "#/" }, "‹ Lights");

  async function load() {
    const last = memory.get("last", null);
    open("Lights", h("div", { class: "stack" }, h("div", {}, back()),
      heading(last?.address === address ? lightTitle(last.name) : "Your light"),
      h("div", { class: "scanning" }), h("p", { class: "quiet", role: "status" }, "Connecting. This can take a few seconds…")));
    try {
      await lettingGo; // or the light would say what the show that was just edited made of it
      const light = await api(lightPath(address));
      const needsEffects = light.light_count > 0 || ["scene", "music", "video"].some((each) => light.capabilities.includes(each));
      const effects = needsEffects ? await api(`${lightPath(address)}/effects`) : null;
      if (!here) return;
      memory.set("last", { address: light.address, name: light.name });
      shown = build(light, effects);
    } catch (error) {
      if (!here) return;
      open("Lights", h("div", { class: "stack" }, h("div", {}, back()), heading("Could not connect"),
        h("p", { class: "bad" }, error.message),
        h("div", {}, h("button", { type: "button", class: "main", onclick: load }, "Try again"))));
    }
  }

  /** The state may have changed elsewhere, such as with the remote. Not asked for all the time, as that would keep the
   * light connected and lock the Govee app out. */
  async function refresh() {
    if (!shown || shown.sender.busy || shown.playing()) return;
    try {
      const light = await api(lightPath(address));
      if (here && !shown.sender.busy && !shown.playing()) shown.update(light.state);
    } catch (error) {
      if (here) toast(error.message);
    }
  }

  function build(light, effects) {
    const can = (capability) => light.capabilities.includes(capability);
    const path = lightPath(address);
    let state = light.state;
    const cleanups = []; // for when the page is left
    const updates = []; // each part of the page follows the light's state

    const sender = new Sender(
      (next) => {
        if (!here) return;
        update(next);
        if (!next.confirmed) toast("The light has not confirmed that change.");
      },
      (error) => {
        if (!here) return;
        update(state);
        toast(error.message);
      },
    );
    // Colour, white, patterns, scenes, music and video replace one another, so they wait as one kind.
    const look = (body, where = "") => sender.push("look", path + where, body);

    // Always visible: the light, power and brightness

    const strip = h("div", { class: "strip", "aria-hidden": "true" });
    const doing = h("p", { class: "quiet", role: "status" });
    let game = null; // the one being played
    updates.push(() => {
      if (game) return; // the strip and the line below it belong to the game
      const steady = state.painting ? state.painting.colors.map((color) => ({ color })) : state.segments.length ? state.segments : [state];
      strip.replaceChildren(...steady.map((each) =>
        h("span", { "--shown": each.color ?? (each.kelvin ? kelvinHex(each.kelvin) : null) })));
      strip.style.opacity = state.on ? 0.35 + 0.65 * ((state.brightness ?? 100) / 100) : 0.12;
      doing.textContent = !state.on ? "Off"
        : state.effect ? `${sentence(state.mode)}: ${sentence(state.effect)}`
        : state.painting ? "Your own painting"
        : state.color ? `On, ${SWATCHES.find(([, hex]) => hex === state.color)?.[0].toLowerCase() ?? state.color}`
        : state.kelvin ? `On, white at ${state.kelvin} K`
        : "On";
    });

    const power = toggle("Power", (on) => sender.push("power", `${path}/${on ? "on" : "off"}`, {}));
    updates.push(() => power.set(Boolean(state.on)));

    const always = h("div", { class: "stack" }, strip, h("div", { class: "row" }, doing, power.el));
    if (can("brightness")) {
      const brightness = slider({
        label: "Brightness", min: 1, max: 100, value: state.brightness ?? 100, format: (n) => `${n}%`,
        onchange: (level) => sender.push("brightness", path, { brightness: level }),
      });
      updates.push(() => state.brightness !== null && brightness.set(state.brightness));
      always.append(brightness.el);
    }

    // One tab for each thing this light can do

    const tabs = [];
    if (can("rgb")) tabs.push(["Colour", colorTab()]);
    if (light.kelvin_range) tabs.push(["White", whiteTab()]);
    if (effects?.patterns?.length) tabs.push(["Patterns", patternsTab()], ["Paint", paintTab()]);
    if (effects?.scenes.length) tabs.push(["Scenes", scenesTab()]);
    if (effects?.music.length) tabs.push(["Music", musicTab()]);
    if (effects?.video.length) tabs.push(["Video", videoTab()]);
    if (light.segment_count > 1 && ["segment_rgb", "segment_colour_temp", "segment_brightness"].some(can)) tabs.push(["Segments", segmentsTab()]);
    if (light.parts.length) tabs.push(["Parts", partsTab()]);
    if (can("segment_rgb") && light.segment_count >= 8) tabs.push(["Game", gameTab()]);
    if (can("brightness")) tabs.push(["Songs", songsTab(address)]);

    function colorTab() {
      const picker = colorPicker((color) => look({ color }));
      updates.push(() => picker.set(state.color));
      return picker.el;
    }

    function whiteTab() {
      const [low, high] = light.kelvin_range;
      const white = kelvinSlider(low, high, (kelvin) => look({ kelvin }));
      updates.push(() => state.kelvin !== null && white.set(state.kelvin));
      return h("div", { class: "stack" }, white.el, h("p", { class: "quiet small" }, "Low is warm like a candle, high is cool like daylight."));
    }

    function patternsTab() {
      const rows = new Map(effects.patterns.map((pattern) => [pattern.name, h("button", {
        type: "button", class: "pattern", "aria-pressed": "false", onclick: () => look({ name: pattern.name }, "/pattern"),
      }, patternPicture(pattern.colors, pattern.motion), h("strong", {}, pattern.name), h("span", { class: "small" }, pattern.description))]));
      const surprise = h("p", { class: "quiet small", role: "status" });
      const speed = slider({
        label: "Speed", min: 0, max: 100, value: 50, live: false,
        onchange: (value) => state.mode === "pattern" && look({ name: state.effect, speed: value }, "/pattern"),
      });
      updates.push(() => {
        const running = state.mode === "pattern" ? state.effect : null;
        rows.forEach((row, name) => row.setAttribute("aria-pressed", String(name === running)));
        surprise.textContent = running?.startsWith("Surprise")
          ? `This one is ${running}. Tap again for another.` : "A new random pattern each time.";
        speed.el.hidden = !(running && state.painting);
        if (state.painting) speed.set(state.painting.speed);
      });
      return h("div", { class: "stack" },
        h("button", { type: "button", class: "main", onclick: () => look({ name: "Surprise" }, "/pattern") }, "Surprise me"),
        surprise, speed.el, h("div", { class: "patterns" }, ...rows.values()));
    }

    function paintTab() {
      let motion = effects.motions[0];
      let speed = 40;
      let brush = "#a064ff";
      let mine = null; // what this page last sent, which needs no reading back
      const send = () => {
        if (!here) return;
        mine = JSON.stringify(cells.colors);
        look({ colors: cells.colors, motion, speed }, "/paint");
      };
      // Only sent when the finger lifts, since each picture takes a third of a second.
      const cells = cellPainter(Array(light.light_count).fill("#000000"), () => brush, send);
      cleanups.push(cells.leave);

      const picker = colorPicker((color) => {
        brush = color;
        off.setAttribute("aria-pressed", "false");
      });
      picker.set(brush);
      const off = h("button", { type: "button", "aria-pressed": "false", onclick: () => {
        brush = "#000000";
        off.setAttribute("aria-pressed", "true");
      } }, "Paint with off");
      const all = (make) => () => {
        cells.set(cells.colors.map(make));
        send();
      };
      const moves = choices(effects.motions, sentence, (chosen) => {
        motion = chosen;
        moves.set(chosen);
        send();
      });
      moves.set(motion);
      const pace = slider({ label: "Speed", min: 0, max: 100, value: speed, live: false, onchange: (value) => {
        speed = value;
        send();
      } });
      updates.push(() => {
        const painting = state.painting;
        if (!painting || cells.busy || JSON.stringify(painting.colors) === mine) return;
        // Whatever painted pattern is running is a starting point to change.
        ({ motion, speed } = painting);
        cells.set(painting.colors);
        mine = JSON.stringify(painting.colors);
        moves.set(motion);
        pace.set(speed);
      });
      return h("div", { class: "stack" },
        h("p", { class: "quiet" }, `Drag across the ${light.light_count} lights to paint them. Start from a pattern if you like: whatever is running appears here.`),
        cells.el,
        h("div", { class: "tools" }, off, h("button", { type: "button", onclick: all(() => brush) }, "Fill"),
          h("button", { type: "button", onclick: all((_, at) => hexOf((at / light.light_count) * 360, 100)) }, "Rainbow"),
          h("button", { type: "button", onclick: all((_, at, colors) => colors[colors.length - 1 - at]) }, "Flip")),
        picker.el, h("div", {}, h("h2", {}, "Motion"), moves.el), pace.el);
    }

    function scenesTab() {
      const list = choices(effects.scenes, String, (scene) => look({ scene }));
      const none = h("p", { class: "quiet", hidden: true }, "No scenes match.");
      const search = h("input", {
        type: "search", placeholder: `Search ${effects.scenes.length} scenes`, "aria-label": "Search scenes",
        oninput: () => {
          const wanted = search.value.trim().toLowerCase();
          let any = false;
          list.buttons.forEach((button, name) => {
            button.hidden = !name.toLowerCase().includes(wanted);
            any ||= !button.hidden;
          });
          none.hidden = any;
        },
      });
      const speedPlace = h("div");
      let speedFor = null;
      updates.push(() => {
        const scene = state.mode === "scene" ? state.effect : null;
        list.set(scene);
        const speed = effects.scene_speeds[scene];
        if (scene === speedFor) return;
        speedFor = scene;
        speedPlace.replaceChildren(...(speed ? [slider({
          label: `Speed of ${scene}`, min: speed.low, max: speed.high, value: speed.default ?? speed.low, live: false,
          onchange: (value) => look({ scene, scene_speed: value }),
        }).el] : []));
      });
      return h("div", { class: "stack" }, search, speedPlace, none, list.el);
    }

    function musicTab() {
      const sensitivity = slider({
        label: "Sensitivity", min: 0, max: 100, value: memory.get("sensitivity", 50), format: (n) => `${n}%`, live: false,
        onchange: (value) => {
          memory.set("sensitivity", value);
          if (state.mode === "music" && state.effect) look({ music: state.effect, sensitivity: value });
        },
      });
      const list = choices(effects.music, sentence, (music) => look({ music, sensitivity: Number(sensitivity.input.value) }));
      updates.push(() => list.set(state.mode === "music" ? state.effect : null));
      return h("div", { class: "stack" }, h("p", { class: "quiet" }, "The light listens to the room with its own microphone."), list.el, sensitivity.el);
    }

    function videoTab() {
      const list = choices(effects.video, sentence, (video) => look({ video }));
      updates.push(() => list.set(state.mode === "video" ? state.effect : null));
      return h("div", { class: "stack" }, h("p", { class: "quiet" }, "The light follows the screen with its camera."), list.el);
    }

    function segmentsTab() {
      const chosen = new Set();
      const numbers = Array.from({ length: light.segment_count }, (_, at) => at + 1);
      const buttons = numbers.map((number) => h("button", {
        type: "button", class: "segment", "aria-pressed": "false", "aria-label": `Segment ${number}`,
        onclick: () => {
          if (!chosen.delete(number)) chosen.add(number);
          mark();
        },
      }, h("i"), String(number)));
      const hint = h("p", { class: "quiet", role: "status" });
      const all = h("button", { type: "button", onclick: () => {
        const every = chosen.size === numbers.length;
        chosen.clear();
        if (!every) numbers.forEach((number) => chosen.add(number));
        mark();
      } });
      // Changes to different segments must not replace each other while waiting.
      const send = (kind, body) => {
        const segments = [...chosen].sort((a, b) => a - b);
        sender.push(`${kind} ${segments}`, `${path}/segments`, { segments, ...body });
      };
      const tools = h("fieldset", { class: "stack", style: "border:0;margin:0;padding:0;min-width:0" });
      if (can("segment_rgb")) tools.append(colorPicker((color) => send("look", { color })).el);
      if (can("segment_colour_temp") && light.kelvin_range) {
        tools.append(kelvinSlider(...light.kelvin_range, (kelvin) => send("look", { kelvin })).el);
      }
      if (can("segment_brightness")) {
        tools.append(slider({
          label: "Segment brightness", min: 0, max: 100, value: 100, format: (n) => `${n}%`,
          onchange: (brightness) => send("brightness", { brightness }),
        }).el);
      }
      function mark() {
        buttons.forEach((button, at) => button.setAttribute("aria-pressed", String(chosen.has(at + 1))));
        all.textContent = chosen.size === numbers.length ? "Clear" : "Select all";
        hint.textContent = chosen.size ? `${chosen.size} selected` : "Tap the segments to change.";
        tools.disabled = chosen.size === 0;
      }
      mark();
      updates.push(() => buttons.forEach((button, at) => {
        const segment = state.segments[at];
        const color = segment?.color ?? (segment?.kelvin ? kelvinHex(segment.kelvin) : null);
        if (color) button.style.setProperty("--shown", color);
        else button.style.removeProperty("--shown");
      }));
      return h("div", { class: "stack" }, h("div", { class: "row" }, hint, all), h("div", { class: "segments" }, ...buttons), tools);
    }

    function partsTab() {
      return h("div", { class: "stack" }, ...light.parts.map((part) => {
        const one = toggle(sentence(part), (on) => sender.push(`part ${part}`, `${path}/parts/${encodeURIComponent(part)}`, { on }));
        updates.push(() => one.set(Boolean(state.parts[part])));
        return h("div", { class: "row" }, h("span", {}, sentence(part)), one.el);
      }));
    }

    function gameTab() {
      const saved = memory.get("game", {});
      const options = { mode: saved.mode ?? "adventure", color: saved.color ?? "#00ff00" };
      const flipKey = `flip ${address}`;
      const keep = () => memory.set("game", options);

      const modes = choices(["adventure", "roam"], (name) => ({ adventure: "Adventure", roam: "Free roam" })[name], (mode) => {
        options.mode = mode;
        keep();
        explain();
      });
      const rules = h("p", { class: "quiet" });
      const key = (name, color) => h("span", {}, h("i", { "--shown": color }), name);
      const legend = h("div", { class: "legend small" });
      function explain() {
        modes.set(options.mode);
        const roam = options.mode === "roam";
        rules.textContent = roam
          ? "You are one light. Walk around, and press space to leave your colour behind or to pick it up."
          : "You are one light. Collect every gem to open the exit, then reach it. Cross traps while they are dark. Press space for a burst that clears enemies close to you.";
        legend.replaceChildren(key("You", options.color), ...(roam ? []
          : [["Gem", "gem"], ["Exit", "exit"], ["Enemy", "enemy"], ["Trap", "trap"]].map(([name, kind]) => key(name, GAME_COLORS[kind]))));
        act.setAttribute("aria-label", roam ? "Paint" : "Burst");
        act.textContent = roam ? "Paint" : "Burst";
      }

      const button = h("button", { type: "button", class: "main", onclick: () => (game ? game.stop() : play()) }, "Play");
      const hold = (label, text, direction) => {
        const el = h("button", {
          type: "button", "aria-label": label,
          onpointerdown: (event) => {
            event.preventDefault();
            game?.press(direction);
            el.setPointerCapture(event.pointerId); // so that a finger that slides off still lets go
          },
          onpointerup: () => game?.release(direction),
          onpointercancel: () => game?.release(direction),
          oncontextmenu: (event) => event.preventDefault(),
        }, text);
        return el;
      };
      const act = h("button", { type: "button", onpointerdown: (event) => {
        event.preventDefault();
        game?.act();
      } });
      const pad = h("div", { class: "pad", hidden: true }, hold("Left", "◀", -1), act, hold("Right", "▶", 1));
      const colors = swatches((hex) => {
        options.color = hex;
        colors.set(hex);
        keep();
        explain();
        game?.recolor(hex);
      });
      colors.set(options.color);
      const flip = h("input", { type: "checkbox", onchange: () => memory.set(flipKey, flip.checked) });
      flip.checked = memory.get(flipKey, false);
      const settings = h("div", { class: "stack" }, modes.el);
      const best = h("p", { class: "quiet small" });
      function showBest() {
        const cleared = memory.get("best level", 0);
        best.textContent = cleared ? `Most levels cleared: ${cleared}` : "";
      }

      function play() {
        const world = new Game({ size: light.segment_count, color: options.color, mode: options.mode });
        let started = false; // once the light is ready, which takes a moment if it was not connected
        let paused = false;
        let trouble = null;
        let sending = false;
        let sent = null;
        let sentAt = 0;
        let last = performance.now();

        function draw() {
          const lights = world.frame();
          strip.replaceChildren(...lights.map((color) => h("span", { "--shown": color })));
          strip.style.opacity = 1;
          const line = trouble ?? (!started ? "Getting the light ready…"
            : paused ? "Paused. Press an arrow, space or a button below to go on."
            : world.phase === "roam" ? "Roaming"
            : world.phase === "hurt" ? "Ouch!"
            : world.phase === "won" ? "Level cleared!"
            : world.phase === "over" ? `Game over. You cleared ${world.level} level${world.level === 1 ? "" : "s"}. Press space to play again.`
            : `Level ${world.level + 1}, ${world.levelName}. Lives: ${world.lives}. Gems: ${world.gems}.`);
          if (doing.textContent !== line) doing.textContent = line;
        }

        /** One picture at a time: whatever happens while one is on its way is in the next. */
        async function send() {
          if (sending || !game) return;
          const lights = world.frame();
          const picture = JSON.stringify(lights);
          // Now and then even if nothing changed, or the light goes back to how it was.
          if (picture === sent && performance.now() - sentAt < 1000) return;
          sending = true;
          try {
            await api(`${path}/live`, { colors: flip.checked ? lights.reverse() : lights });
            [sent, sentAt, trouble] = [picture, performance.now(), null];
            if (!started) {
              started = true;
              last = performance.now();
            }
          } catch (error) {
            trouble = `${error.message.replace(/[.?]?$/, (end) => end || ".")} Still trying.`;
            await new Promise((resolve) => setTimeout(resolve, 500));
          } finally {
            sending = false;
          }
        }

        const timer = setInterval(() => {
          const now = performance.now();
          if (started && !paused && !trouble) {
            world.tick(Math.min(100, now - last));
            if (world.mode === "adventure" && world.level > memory.get("best level", 0)) memory.set("best level", world.level);
          }
          last = now;
          draw();
          send();
        }, 33);

        const ready = () => {
          if (!paused) return started && !trouble;
          paused = false; // the press that ends a pause does nothing else
          return false;
        };
        const KEYS = {
          ArrowLeft: -1, ArrowDown: -1, KeyA: -1, KeyS: -1, ArrowRight: 1, ArrowUp: 1, KeyD: 1, KeyW: 1, Space: 0,
        };
        const keydown = (event) => {
          if (event.metaKey || event.ctrlKey || event.altKey) return; // the browser's own shortcuts
          if (event.code === "Escape") return void game.stop();
          if (!(event.code in KEYS) || event.target.type === "text") return;
          event.preventDefault(); // these would scroll the page, or press whatever was clicked last
          if (event.repeat || !ready()) return;
          const direction = KEYS[event.code];
          if (direction) world.press(direction);
          else world.act();
          draw();
          send();
        };
        const keyup = (event) => {
          if (!(event.code in KEYS) || event.target.type === "text") return;
          event.preventDefault();
          world.release(KEYS[event.code]);
        };
        const away = () => {
          world.releaseAll(); // the key may be let go where this page cannot see it
          if (started && world.phase !== "over") paused = true;
        };
        const hidden = () => document.hidden && away();
        addEventListener("keydown", keydown);
        addEventListener("keyup", keyup);
        addEventListener("blur", away);
        document.addEventListener("visibilitychange", hidden);

        game = {
          press: (direction) => ready() && world.press(direction),
          release: (direction) => world.release(direction),
          act: () => ready() && world.act(),
          recolor: (hex) => (world.color = hex),
          async stop() {
            clearInterval(timer);
            removeEventListener("keydown", keydown);
            removeEventListener("keyup", keyup);
            removeEventListener("blur", away);
            document.removeEventListener("visibilitychange", hidden);
            game = null;
            showBest();
            settings.hidden = false;
            pad.hidden = true;
            button.textContent = "Play";
            button.disabled = true;
            doing.textContent = "Putting the light back…";
            // A picture still on its way would start the game on the light again.
            while (sending) await new Promise((resolve) => setTimeout(resolve, 20));
            try {
              const end = await api(`${path}/live/stop`, {});
              if (!here) return;
              update(end.state);
              if (!end.restored) toast("The light did not say enough about what it showed before to bring it back. Choose something again.");
            } catch (error) {
              if (!here) return;
              update(state);
              toast(error.message);
            } finally {
              button.disabled = false;
            }
          },
        };
        settings.hidden = true;
        pad.hidden = false;
        button.textContent = "Stop";
        strip.scrollIntoView?.({ block: "start" });
        draw();
        send();
      }

      explain();
      showBest();
      cleanups.push(() => game?.stop());
      return h("div", { class: "stack" }, settings, rules, legend, h("div", { class: "row" }, button, best), pad,
        h("p", { class: "quiet small keys" }, "Arrow keys or A and D move, space acts, Esc stops."),
        h("div", {}, h("h2", {}, "Your colour"), colors.el),
        h("label", { class: "check" }, flip, "Swap left and right"));
    }

    const names = tabs.map(([name]) => name);
    const panels = new Map(tabs);
    const bar = names.map((name) => h("button", { type: "button", "aria-pressed": "false", onclick: () => choose(name) }, name));
    function choose(name) {
      bar.forEach((button, at) => button.setAttribute("aria-pressed", String(names[at] === name)));
      panels.forEach((panel, key) => (panel.hidden = key !== name));
      if (name !== "Game") game?.stop();
      memory.set("tab", name);
    }

    function update(next) {
      state = next;
      updates.forEach((each) => each());
    }

    update(state);
    const running = { pattern: "Patterns", painting: "Paint", scene: "Scenes", music: "Music", video: "Video" }[state.mode] ?? (state.kelvin ? "White" : "Colour");
    const wanted = [memory.get("tab", null), running].find((name) => names.includes(name)) ?? names[0];
    if (wanted) choose(wanted);

    open(lightTitle(light.name), h("div", { class: "stack" }, h("div", {}, back()),
      h("div", { class: "stack columns" },
        h("div", { class: "stack" }, heading(lightTitle(light.name)), always),
        h("div", { class: "stack" }, h("nav", { class: "tabs", "aria-label": "Controls" }, ...bar), ...panels.values()))));
    bar[names.indexOf(wanted)]?.scrollIntoView?.({ block: "nearest", inline: "center" });
    showBeat();
    return { update, sender, playing: () => game !== null, leave: () => cleanups.forEach((each) => each()) };
  }

  load();
  return {
    leave() {
      here = false;
      shown?.leave();
    },
    wake: refresh,
  };
}

function kelvinSlider(low, high, onchange) {
  const track = `linear-gradient(to right, ${kelvinHex(low)}, ${kelvinHex((low + high) / 2)}, ${kelvinHex(high)})`;
  return slider({ label: "White", min: low, max: high, step: 100, value: Math.min(high, Math.max(low, 4000)), format: (n) => `${n} K`, track, onchange });
}

// Songs, played on the computer that runs the server

let beat = null;
let drawSongs = null; // redraws the song list, while a light's page shows one
let beatRequests = 0; // to tell when an answer is older than the last tap

// An answer the server gave before the last change would move the slider back, so those on their way are ignored.
const volumeSender = new Sender(() => beatRequests++, (error) => {
  beatRequests++;
  toast(error.message);
  pollBeat(); // to show the volume it still has
});

function songsTab(address) {
  const saved = memory.get("beat", {});
  const options = { bright: saved.bright ?? 100, dim: saved.dim ?? 10, delay: saved.delay ?? 0, color: saved.color ?? null, flash_limit: true };
  let pulsing = saved.pulsing ?? true; // or else songs only play, and the light stays as it is
  const keep = () => memory.set("beat", { pulsing, bright: options.bright, dim: options.dim, delay: options.delay, color: options.color });

  const list = h("ul", { class: "songs" });
  const note = h("p", { class: "quiet" });
  const volume = slider({ label: "Volume", min: 0, max: 100, value: 100, format: (n) => (n === 0 ? "Muted" : `${n}%`), onchange: (n) => {
    beat.volume = n;
    volumeSender.push("volume", "/beat/volume", { volume: n });
  } });
  volume.input.disabled = true; // until the server has said what it is
  const colors = swatches((hex) => {
    options.color = hex;
    colors.set(hex);
    keep();
  }, "Current");
  colors.set(options.color);
  const bright = slider({ label: "On the beat", min: 2, max: 100, value: options.bright, format: (n) => `${n}%`, onchange: (n) => {
    options.bright = n;
    if (options.dim >= n) dim.set((options.dim = n - 1));
    keep();
  } });
  const dim = slider({ label: "Between beats", min: 1, max: 99, value: options.dim, format: (n) => `${n}%`, onchange: (n) => {
    options.dim = n;
    if (options.bright <= n) bright.set((options.bright = n + 1));
    keep();
  } });
  const delay = slider({
    label: "Light timing", min: -300, max: 600, step: 10, value: options.delay, onchange: (n) => { options.delay = n; keep(); },
    format: (n) => (n === 0 ? "On time" : `${Math.abs(n)} ms ${n > 0 ? "later" : "earlier"}`),
  });
  const warning = h("p", { class: "warn small", role: "alert", hidden: true },
    "Fast songs may now flash more than three times a second, which can trigger seizures in people with photosensitive epilepsy.");
  // Not remembered: turning the limit off should be a choice each time.
  const fast = h("input", { type: "checkbox", onchange: () => {
    options.flash_limit = !fast.checked;
    warning.hidden = !fast.checked;
  } });

  const pulse = toggle("Pulse the light to the beat", (on) => {
    pulsing = on;
    keep();
    show();
  });
  pulse.set(pulsing);
  const later = h("p", { class: "quiet small", role: "status", hidden: true });
  const color = h("div", {}, h("h2", {}, "Colour"), colors.el);
  const pulseOnly = h("div", { class: "stack" }, bright.el, dim.el, delay.el);
  const about = h("summary");
  // The flash limit is for timed shows too, so it stays in sight for them when songs do not pulse the light.
  const settings = h("details", {}, about, h("div", { class: "stack" }, pulseOnly,
    h("label", { class: "check" }, fast, "Allow more than three flashes a second"), warning));

  const opened = new Set(); // paths of the folders that are open, as the list is drawn again whenever something changes
  const rows = (folder, busy) => [
    ...folder.folders.map((each) => h("li", {}, h("details", {
      open: opened.has(each.path),
      ontoggle: (event) => (event.target.open ? opened.add(each.path) : opened.delete(each.path)),
    }, h("summary", {}, h("span", {}, each.title)), h("ul", { class: "songs" }, ...rows(each, busy))))),
    ...folder.songs.map((song) => {
      const timed = beat.timed.includes(song);
      const play = () => beatRequest("/beat", pulsing ? { song, light: address, ...options } : { song });
      const perform = () => beatRequest("/show/play", { song, flash_limit: options.flash_limit });
      const button = (text, label, onclick) => h("button", { type: "button", disabled: busy, "aria-label": `${label} ${songTitle(song)}`, onclick }, text);
      return h("li", {}, h("span", {}, songTitle(song)), h("div", { class: "song-buttons" },
        h("a", { class: "button", href: `#/show/${encodeURIComponent(song)}`, "aria-label": `Timed show for ${songTitle(song)}` }, timed ? "Edit show" : "Timed"),
        timed && pulsing ? button("Pulse", "Pulse to", play) : button("Play", "Play", play),
        ...(timed ? [button("Play show", "Play the timed show for", perform)] : [])));
    }),
  ];

  const show = () => {
    color.hidden = pulseOnly.hidden = !pulsing;
    about.textContent = pulsing ? "Pulse settings" : "Timed show settings";
    settings.hidden = !pulsing && !beat?.timed.length;
    if (!beat) return;
    // Whether a light pulses is settled when a song starts.
    later.textContent = beat.phase !== "idle" && !beat.show && pulsing !== (beat.light === address) ? "Changes with the next song you play." : "";
    later.hidden = !later.textContent;
    note.className = beat.problem ? "bad" : "quiet";
    note.textContent = beat.problem ? capital(beat.problem)
      : beat.songs.length ? `Plays on the computer, not on this device. ${pulsing
        ? "With the colour on Current, a running pattern keeps going and pulses to the beat." : "The light stays as it is."} Timed lets you paint what your lights do throughout a song.`
      : "No songs yet. Put MP3, WAV, FLAC or OGG files in the songs folder on the computer.";
    volume.set(beat.volume);
    volume.input.disabled = Boolean(beat.problem);
    const busy = beat.phase === "starting" || beat.phase === "stopping";
    list.replaceChildren(...rows(songFolders(beat.problem ? [] : beat.songs), busy));
  };
  drawSongs = show;
  show();
  return h("div", { class: "stack" }, note, volume.el,
    h("div", {}, h("div", { class: "row" }, h("span", {}, "Pulse the light to the beat"), pulse.el), later), list, color, settings);
}

async function beatRequest(path, body) {
  const turn = ++beatRequests;
  // Show it at once; starting and stopping take a moment. Until the server answers, lights in use are not back yet.
  const show = path === "/show/play" || Boolean(beat?.show && !body.light);
  if (beat) setBeat({ ...beat, phase: body.song ? "starting" : "stopping", song: body.song ?? beat.song, light: body.light ?? beat.light, show, problems: [], error: null });
  try {
    const next = await api(path, body);
    if (turn === beatRequests) setBeat(next);
  } catch (error) {
    toast(error.message);
    if (turn === beatRequests) beatRequests++;
  }
  pollBeat(); // now, and from then on as often as playing needs
}

const usesLights = (now) => Boolean(now?.light || now?.show); // which then have no steady state to show

function setBeat(next) {
  const before = beat;
  beat = volumeSender.busy ? { ...next, volume: before.volume } : next; // the server has yet to hear of the newest volume
  if (JSON.stringify(before) !== JSON.stringify(beat)) showBeat();
  if (before && before.phase !== "idle" && next.phase === "idle") {
    if (next.error) toast(capital(next.error));
  }
  if (usesLights(before) && !usesLights(next)) page.wake(); // the light is back to how it was
}

function showBeat() {
  drawSongs?.();
  const bar = $("beat-bar");
  bar.hidden = !beat || beat.phase === "idle";
  if (bar.hidden) return;
  const doing = {
    starting: beat.show ? "Getting the lights ready for" : beat.light ? "Finding the beat in" : "Starting",
    playing: "Playing",
    stopping: "Stopping",
  }[beat.phase];
  bar.replaceChildren(h("div", { role: "status" }, `${doing} ${songTitle(beat.song ?? "")}`,
    ...beat.problems.map((problem) => h("div", { class: "warn small" }, problem))),
    h("button", { type: "button", class: "main", disabled: beat.phase === "stopping", onclick: () => beatRequest("/beat/stop", {}) }, "Stop"));
}

let beatTimer;
async function pollBeat() {
  clearTimeout(beatTimer);
  const turn = beatRequests;
  try {
    const next = await api("/beat");
    if (turn === beatRequests) setBeat(next);
  } catch {} // whatever the person does next will say so
  clearTimeout(beatTimer);
  if (!document.hidden) beatTimer = setTimeout(pollBeat, beat && beat.phase !== "idle" ? 1500 : 5000);
}

addEventListener("hashchange", route);
document.addEventListener("visibilitychange", () => {
  if (document.hidden) return;
  pollBeat();
  if (!usesLights(beat)) page.wake();
});
route();
pollBeat();
