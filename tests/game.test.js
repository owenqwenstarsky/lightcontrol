// Plays the game by its rules alone. Run by test_game.py, or by itself: node --test tests/game.test.js
"use strict";
const { test } = require("node:test");
const assert = require("node:assert/strict");
const { Game, LEVELS, GAME_COLORS, shade } = require("../src/lightcontrol/web/game.js");

const ME = "#00ff00";
const wait = (game, ms) => {
  for (let passed = 0; passed < ms; passed += 20) game.tick(20);
};
const at = (level, options) => {
  const game = new Game(options);
  game.level = level;
  game.begin();
  wait(game, 700);
  assert.equal(game.phase, "playing");
  return game;
};
const tap = (game, direction) => {
  game.press(direction);
  game.release(direction);
};

test("each press moves one light, holding keeps going, and the ends stop you", () => {
  const game = new Game({ mode: "roam" });
  assert.equal(game.at, 7);
  tap(game, 1);
  tap(game, 1);
  assert.equal(game.at, 9);
  game.press(-1);
  assert.equal(game.at, 8, "at once");
  game.press(-1);
  assert.equal(game.at, 8, "the computer's own key repeat does not count");
  wait(game, 240);
  assert.equal(game.at, 8);
  wait(game, 240);
  assert.equal(game.at, 6);
  wait(game, 3000);
  assert.equal(game.at, 0);
  game.press(1);
  wait(game, 280);
  assert.equal(game.at, 2, "the newest direction wins");
  game.release(1);
  wait(game, 400);
  assert.equal(game.at, 0, "and the older one goes on after it");
  game.release(-1);
  wait(game, 1000);
  assert.equal(game.at, 0);
});

test("roaming leaves colours behind and picks them up", () => {
  const game = new Game({ mode: "roam", color: "#a064ff" });
  game.act();
  assert.equal(game.frame()[7], "#a064ff");
  tap(game, 1);
  assert.equal(game.frame()[7], shade("#a064ff", 0.25));
  game.color = ME;
  assert.equal(game.frame()[8], ME);
  tap(game, -1);
  game.act();
  tap(game, 1);
  assert.equal(game.frame().filter((color) => color !== "#000000").length, 1);
});

test("the exit opens once every gem is collected", () => {
  const game = at(0);
  assert.equal(game.frame()[7], GAME_COLORS.gem);
  assert.equal(game.frame()[14], shade(GAME_COLORS.exit, 0.2));
  for (let n = 0; n < 7; n++) tap(game, 1);
  assert.equal(game.gems, 1);
  assert.equal(game.frame()[14], GAME_COLORS.exit);
  for (let n = 0; n < 7; n++) tap(game, 1);
  assert.equal(game.phase, "won");
  assert.deepEqual(new Set(game.frame()), new Set([ME]));
  wait(game, 1200);
  assert.equal(game.level, 1);
  assert.equal(game.lives, 3);
});

test("a locked exit does nothing", () => {
  const game = at(3);
  for (let n = 0; n < 7; n++) tap(game, 1);
  assert.equal(game.at, game.exit);
  assert.equal(game.phase, "playing");
});

test("enemies come for you, a burst stops them, and three hits end the game", () => {
  let game = at(1);
  while (game.enemies[0].at > 2) game.tick(20);
  assert.equal(game.phase, "playing");
  game.act();
  assert.equal(game.enemies.length, 0);
  assert.equal(game.frame()[2], GAME_COLORS.burst);
  assert.equal(game.frame()[0], ME);
  wait(game, 300);
  assert.equal(game.frame()[2], "#000000");

  game = at(1);
  for (const left of [2, 1, 0]) {
    while (game.phase === "playing") game.tick(20);
    assert.equal(game.phase, "hurt");
    assert.equal(game.lives, left);
    assert.deepEqual(new Set(game.frame()), new Set([GAME_COLORS.enemy]));
    wait(game, 1000);
    assert.equal(game.phase, "hurt", "it does not flash");
    wait(game, 850);
  }
  assert.equal(game.phase, "over");
  assert.equal(game.frame()[0], ME);
  assert.equal(game.frame()[1], shade(GAME_COLORS.enemy, 0.2));
  game.act();
  assert.deepEqual([game.level, game.lives, game.phase], [0, 3, "ready"]);
});

test("a burst does not reach far, and takes a while to come back", () => {
  const game = at(1);
  game.act();
  assert.equal(game.enemies.length, 1);
  wait(game, 300);
  game.act();
  assert.equal(game.burst, 0);
  wait(game, 400);
  game.act();
  assert.ok(game.burst > 0);
});

test("a trap lights up before it hurts", () => {
  const game = at(2);
  for (let n = 0; n < 7; n++) tap(game, 1);
  assert.equal(game.phase, "playing");
  while (!game.trapsLit) game.tick(20);
  assert.equal(game.frame()[8], GAME_COLORS.trap);
  wait(game, 280);
  assert.equal(game.phase, "playing");
  wait(game, 100);
  assert.equal(game.phase, "hurt");
});

/** Someone careful: bursts when an enemy is near, and crosses traps only with time to spare. */
function careful(game) {
  const target = game.gemsLeft.size
    ? [...game.gemsLeft].sort((a, b) => Math.abs(a - game.at) - Math.abs(b - game.at))[0]
    : game.exit;
  const direction = Math.sign(target - game.at);
  if (game.enemies.some((enemy) => Math.abs(enemy.at - game.at) <= 2)) return game.act();
  let wide = 0;
  while (game.traps.has(game.at + direction * (wide + 1))) wide++;
  const dark = 2800 - 1300 - (game.trapClock % 2800); // until they light up
  if (wide && !game.traps.has(game.at) && dark < (wide + 1) * 170) return;
  tap(game, direction);
}

for (const size of [8, 10, 15, 20, 30]) {
  test(`every level can be cleared on ${size} lights, at first and at full speed`, () => {
    for (let level = 0; level < LEVELS.length; level++) {
      for (const round of [0, 20]) {
        const game = at(level + round * LEVELS.length, { size });
        assert.equal(new Set([game.at, game.exit, ...game.gemsLeft]).size, 2 + game.gemsLeft.size, "things keep apart");
        for (let ms = 0; ms < 60000 && game.phase === "playing"; ms += 20) {
          if (ms % 180 === 0) careful(game);
          if (game.phase === "playing") game.tick(20);
        }
        assert.equal(game.phase, "won", `${LEVELS[level][0]}, round ${round}`);
      }
    }
  });
}

test("every picture is one whole colour per light", () => {
  for (const size of [8, 15, 23]) {
    const game = new Game({ size });
    for (let n = 0; n < 4000; n++) {
      if (n % 7 === 0) tap(game, n % 3 ? 1 : -1);
      if (n % 31 === 0) game.act();
      game.tick(33);
      const lights = game.frame();
      assert.equal(lights.length, size);
      assert.ok(lights.every((color) => /^#[0-9a-f]{6}$/.test(color)));
    }
  }
});
