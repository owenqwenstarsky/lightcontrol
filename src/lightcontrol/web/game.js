"use strict";

// The rules of the game, and nothing else: no page, no light and no clock, so that tests can play it.
// The world is a row of lights. Someone calls `tick` with the time that passed, and shows `frame()`.

const GAME_COLORS = { enemy: "#ff0000", gem: "#ffb000", trap: "#b400ff", exit: "#0050ff", burst: "#ffffff" };
const OFF = "#000000";

/** P you, * gem, e enemy, ~ trap, G exit. Drawn for 15 lights and stretched to fit others. */
const LEVELS = [
  ["First steps", "P......*......G"],
  ["Something red", "P...*....e....G"],
  ["Mind the gap", "P...*..~~..*..G"],
  ["Go back for it", "*......P......G"],
  ["Two gates", "P..~..*.~..e..G"],
  ["Surrounded", "e..*...P..*..eG"],
  ["Both ways", "*.~~..P..~~.e.G"],
  ["Everything", "P.~.*.~.e.~.*eG"],
];

// All in milliseconds. A strip shows about ten changes a second and a step takes two, so holding a key walks no faster.
const FIRST_REPEAT = 260; // from pressing a key to when holding it starts to count
const REPEAT = 200;
const READY = 700;
const SHOW_END = 1100; // how long losing or winning fills the lights: slow, as fast flashing can be harmful
const BURST = 260;
const BURST_AGAIN = 650;
const REACH = 2;
const TRAP_ON = 1300;
const TRAP_OFF = 1500;
const TRAP_WARNING = 350; // a trap lights up this long before it hurts, as the light shows it late
const ENEMY_STEP = 850;
const FASTEST_ENEMY = 350;
const LIVES = 3;

/** The same colour with a part of its light. */
function shade(hex, part) {
  return "#" + [1, 3, 5].map((at) => Math.round(parseInt(hex.slice(at, at + 2), 16) * part).toString(16).padStart(2, "0")).join("");
}

class Game {
  constructor({ size = 15, color = "#00ff00", mode = "adventure" } = {}) {
    this.size = size;
    this.color = color;
    this.mode = mode;
    this.held = []; // directions being pressed, the newest last
    this.untilRepeat = 0;
    this.restart();
  }

  restart() {
    this.level = 0;
    this.lives = LIVES;
    this.gems = 0;
    this.paint = new Map(); // free roam: place to colour
    if (this.mode === "roam") {
      this.phase = "roam";
      this.at = Math.floor(this.size / 2);
    } else this.begin();
  }

  get levelName() {
    return LEVELS[this.level % LEVELS.length][0];
  }

  begin() {
    const map = LEVELS[this.level % LEVELS.length][1];
    const place = (at) => Math.round((at * (this.size - 1)) / (map.length - 1));
    const all = (kind) => [...map].flatMap((each, at) => (each === kind ? [place(at)] : []));
    this.at = all("P")[0];
    this.exit = all("G")[0];
    this.gemsLeft = new Set(all("*"));
    this.enemies = all("e").map((at) => ({ at, wait: this.enemyStep }));
    // A wide trap stays wide on a longer strip.
    this.traps = new Set(Array.from({ length: this.size }, (_, at) => at)
      .filter((at) => map[Math.round((at * (map.length - 1)) / (this.size - 1))] === "~"));
    this.trapClock = 0;
    this.burst = 0;
    this.untilBurst = 0;
    this.enter("ready");
  }

  enter(phase) {
    this.phase = phase;
    this.clock = 0;
  }

  /** Enemies hurry a little more each time all the levels have been cleared. */
  get enemyStep() {
    return Math.max(FASTEST_ENEMY, ENEMY_STEP * 0.8 ** Math.floor(this.level / LEVELS.length));
  }

  get trapsLit() {
    return this.trapClock % (TRAP_OFF + TRAP_ON) >= TRAP_OFF;
  }

  get trapsHurt() {
    return this.trapClock % (TRAP_OFF + TRAP_ON) >= TRAP_OFF + TRAP_WARNING;
  }

  get moving() {
    return this.phase === "playing" || this.phase === "roam";
  }

  // What the player does

  press(direction) {
    if (this.held.includes(direction)) return; // a held key repeats by itself, at the computer's own speed
    this.held.push(direction);
    this.untilRepeat = FIRST_REPEAT;
    this.step(direction);
  }

  release(direction) {
    this.held = this.held.filter((each) => each !== direction);
  }

  releaseAll() {
    this.held = [];
  }

  /** The one other button: a burst in an adventure, paint when roaming, and again when the game is over. */
  act() {
    if (this.phase === "over") this.restart();
    else if (this.phase === "roam") {
      if (!this.paint.delete(this.at)) this.paint.set(this.at, this.color);
    } else if (this.phase === "playing" && this.untilBurst <= 0) {
      this.burst = BURST;
      this.untilBurst = BURST_AGAIN;
      this.strike();
    }
  }

  // What happens

  step(direction) {
    if (!this.moving) return;
    this.at = Math.min(this.size - 1, Math.max(0, this.at + direction));
    if (this.phase === "playing") this.arrive();
  }

  tick(ms) {
    this.clock += ms;
    if (this.phase === "ready" && this.clock >= READY) this.enter("playing");
    else if (this.phase === "won" && this.clock >= SHOW_END) {
      this.level++;
      this.begin();
    } else if (this.phase === "hurt" && this.clock >= SHOW_END) {
      if (this.lives > 0) this.begin();
      else this.enter("over");
    }
    if (!this.moving) return;

    if (this.held.length && (this.untilRepeat -= ms) <= 0) {
      this.untilRepeat += REPEAT;
      this.step(this.held.at(-1));
    }
    if (this.phase !== "playing") return; // roaming, or that step ended the level

    this.trapClock += ms;
    this.untilBurst -= ms;
    this.burst = Math.max(0, this.burst - ms);
    this.strike();
    for (const enemy of this.enemies) {
      enemy.wait -= ms;
      if (enemy.wait > 0) continue;
      enemy.wait += this.enemyStep;
      const next = enemy.at + Math.sign(this.at - enemy.at);
      if (!this.enemies.some((other) => other !== enemy && other.at === next)) enemy.at = next;
    }
    this.strike();
    this.arrive();
  }

  strike() {
    if (this.burst > 0) this.enemies = this.enemies.filter((enemy) => Math.abs(enemy.at - this.at) > REACH);
  }

  /** What being where the player is now means. */
  arrive() {
    if (this.enemies.some((enemy) => enemy.at === this.at) || (this.trapsHurt && this.traps.has(this.at))) {
      this.lives--;
      this.enter("hurt");
      return;
    }
    if (this.gemsLeft.delete(this.at)) this.gems++;
    if (this.at === this.exit && this.gemsLeft.size === 0) this.enter("won");
  }

  // What it looks like

  /** A colour for each light. */
  frame() {
    const lights = Array(this.size).fill(OFF);
    if (this.phase === "hurt") return lights.fill(GAME_COLORS.enemy);
    if (this.phase === "won") return lights.fill(this.color);
    if (this.phase === "over") {
      // How far it went, as a bar of levels.
      return lights.map((_, at) => (at < this.level ? this.color : shade(GAME_COLORS.enemy, 0.2)));
    }
    if (this.phase === "roam") this.paint.forEach((color, at) => (lights[at] = shade(color, 0.25)));
    else {
      for (const at of this.traps) lights[at] = this.trapsLit ? GAME_COLORS.trap : shade(GAME_COLORS.trap, 0.2);
      lights[this.exit] = this.gemsLeft.size ? shade(GAME_COLORS.exit, 0.2) : GAME_COLORS.exit;
      for (const at of this.gemsLeft) lights[at] = GAME_COLORS.gem;
      for (const { at } of this.enemies) lights[at] = GAME_COLORS.enemy;
      if (this.burst > 0) lights.fill(GAME_COLORS.burst, Math.max(0, this.at - REACH), this.at + REACH + 1);
    }
    lights[this.at] = this.color;
    return lights;
  }
}

if (typeof module !== "undefined") module.exports = { Game, LEVELS, GAME_COLORS, shade };
