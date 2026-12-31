// Edits timed shows as the web app does. Run by test_show.py, or by itself: node --test tests/show.test.js
"use strict";
const { test } = require("node:test");
const assert = require("node:assert/strict");
const show = require("../src/lightcontrol/web/show.js");

const [RED, BLUE, BLACK] = ["#ff0000", "#0000ff", "#000000"];
const track = (rows, more = {}) => ({
  light: "A", name: "Desk", model: "H617A", segments: rows.length, delay: 0, background: BLACK, rows, effects: [], brightness: [], ...more,
});
const box = (start, end, top = 0, bottom = top) => ({ start, end, top, bottom });

/** Every rule the server checks. */
function sound(each) {
  for (const spans of [...each.rows, each.effects.map((one) => [one.start, one.end])]) {
    let last = 0;
    for (const [start, end] of spans) {
      assert.ok(Number.isInteger(start) && Number.isInteger(end) && last <= start && start < end, JSON.stringify(spans));
      last = end;
    }
  }
  each.brightness.forEach(([time, level], at) => {
    assert.ok(Number.isInteger(time) && Number.isInteger(level) && level >= 1 && level <= 100, JSON.stringify(each.brightness));
    assert.ok(at === 0 ? time >= 0 : each.brightness[at - 1][0] < time, JSON.stringify(each.brightness));
  });
}

/** Any edit an editor could make, over and over. */
function* randomEdits(count) {
  let seed = 7;
  const chance = (limit) => (seed = (seed * 48271) % 2147483647) % limit;
  const color = () => [RED, BLUE, "#12ab34"][chance(3)];
  const DURATION = 5000;
  let now = track([[], [], [], []]);
  for (let n = 0; n < count; n++) {
    const start = chance(DURATION - 1);
    const end = Math.min(DURATION, start + 1 + chance(900));
    const top = chance(6) - 1;
    const area = box(start, end, top, Math.min(4, top + chance(5)));
    const inside = box(start, end, chance(2), 2 + chance(2));
    const copy = show.copyBox(now, area);
    const paste = (what) => show.pasteCopy(now, what, chance(DURATION) - 200, chance(5) - 2, DURATION);
    now = [
      () => show.paintBox(now, inside, color()),
      () => show.gradientBox(now, inside, color(), color(), chance(2) === 1),
      () => show.sweepLine(now, { row: chance(4), time: start }, { row: chance(4), time: end }, 1 + chance(300), color(), DURATION),
      () => show.fillFrom(now, chance(4), start, color(), DURATION),
      () => show.clearBox(now, area),
      () => paste(copy),
      () => paste(show.stretchCopy(copy, 1 + chance(1500))),
      () => paste(show.reverseCopy(show.mirrorCopy(copy))),
      () => paste(show.recolorCopy(copy, color())),
      () => ({ ...now, effects: show.putEffect(now.effects, { start, end, kind: "white", kelvin: 3000 }) }),
      () => ({ ...now, brightness: show.putPoint(now.brightness, start, 1 + chance(100)) }),
      () => ({ ...now, brightness: show.putPoints(now.brightness, start, end, show.pulsePoints([100, 600, 1100, 1600, 2100], start, end, 90, 20)) }),
    ][chance(12)]();
    yield now;
  }
}

if (process.argv.includes("--example")) {
  let n = 0;
  for (const each of randomEdits(2000)) if (n++ % 10 === 0) console.log(JSON.stringify(each));
  return;
}

test("whatever is done, a show can be saved", () => {
  for (const each of randomEdits(5000)) sound(each);
});

test("paint goes over what was there and joins what is alike", () => {
  let row = show.paintSpan([], 100, 200, RED);
  row = show.paintSpan(row, 200, 300, RED);
  assert.deepEqual(row, [[100, 300, RED, null]]);
  row = show.paintSpan(row, 150, 180, BLUE);
  assert.deepEqual(row, [[100, 150, RED, null], [150, 180, BLUE, null], [180, 300, RED, null]]);
  assert.deepEqual(show.paintSpan(row, 120, 400, null), [[100, 120, RED, null]]);
  assert.equal(show.paintSpan(row, 5, 5, BLUE), row);
});

test("a fade that is cut goes on as it was", () => {
  const row = show.paintSpan(show.paintSpan([], 0, 1000, BLACK, BLUE), 400, 600, RED);
  assert.deepEqual(row, [[0, 400, BLACK, "#000066"], [400, 600, RED, null], [600, 1000, "#000099", BLUE]]);
});

test("a gradient goes over time or along the light", () => {
  const empty = track([[], [], [], []]);
  assert.deepEqual(show.gradientBox(empty, box(0, 9, 1, 2), RED, BLUE, false).rows, [[], [[0, 9, RED, BLUE]], [[0, 9, RED, BLUE]], []]);
  assert.deepEqual(show.gradientBox(empty, box(0, 9, 0, 2), RED, BLUE, true).rows.map((row) => row[0]?.[2]), [RED, "#800080", BLUE, undefined]);
});

test("a sweep lights one segment after another, in either direction", () => {
  const down = show.sweepLine(track([[], [], []]), { row: 0, time: 0 }, { row: 2, time: 200 }, 50, RED, 1000);
  assert.deepEqual(down.rows, [[[0, 50, RED, null]], [[100, 150, RED, null]], [[200, 250, RED, null]]]);
  const up = show.sweepLine(track([[], [], []]), { row: 2, time: 900 }, { row: 0, time: 980 }, 50, RED, 1000);
  assert.deepEqual(up.rows, [[[980, 1000, RED, null]], [[940, 990, RED, null]], [[900, 950, RED, null]]]);
  const all = show.sweepLine(track([[], []]), { row: 0, time: 10 }, { row: 1, time: 10 }, 5, RED, 1000);
  assert.deepEqual(all.rows, [[[10, 15, RED, null]], [[10, 15, RED, null]]]);
});

test("fill recolours what touches, and no more", () => {
  const before = track([[[0, 10, RED, null]], [[5, 20, RED, null], [50, 60, RED, null]], [[20, 30, RED, null]]]);
  const after = show.fillFrom(before, 0, 5, BLUE, 100);
  assert.deepEqual(after.rows, [[[0, 10, BLUE, null]], [[5, 20, BLUE, null], [50, 60, RED, null]], [[20, 30, RED, null]]]);
  const walls = track([[[10, 20, RED, null]], [[0, 100, RED, null]], []]);
  assert.deepEqual(show.fillFrom(walls, 0, 50, BLUE, 100).rows, [[[10, 20, RED, null], [20, 100, BLUE, null]], [[0, 100, RED, null]], []]);
});

test("a copy takes the lanes that the box covers", () => {
  const effects = [{ start: 0, end: 150, kind: "white", kelvin: 3000 }];
  const from = track([[[0, 150, RED, null]], []], { effects, brightness: [[0, 100], [200, 50]] });
  const rows = show.copyBox(from, box(100, 200, 0, 1));
  assert.deepEqual([rows.rows, rows.effects, rows.points], [[[[0, 50, RED, null]], []], null, null]);
  const all = show.copyBox(from, box(100, 200, -1, 2));
  assert.deepEqual(all.effects, [{ ...effects[0], start: 0, end: 50 }]);
  assert.deepEqual(all.points, [[0, 75], [99, 50]]);

  const pasted = show.pasteCopy(from, all, 300, 0, 380);
  assert.deepEqual(pasted.rows, [[[0, 150, RED, null], [300, 350, RED, null]], []]);
  assert.deepEqual(pasted.effects.map((each) => [each.start, each.end]), [[0, 150], [300, 350]]);
  assert.equal(show.levelAt(pasted.brightness, 100), 75);
  assert.equal(show.levelAt(pasted.brightness, 299), 50);
  assert.equal(show.levelAt(pasted.brightness, 300), 75);
});

test("a paste replaces, also with nothing, and stays on the light", () => {
  const from = track([[[0, 10, RED, null]], []]);
  const copy = show.copyBox(from, box(0, 20, 0, 1));
  const full = track([[[0, 100, BLUE, null]], [[0, 100, BLUE, null]]]);
  assert.deepEqual(show.pasteCopy(full, copy, 50, 0, 100).rows,
    [[[0, 50, BLUE, null], [50, 60, RED, null], [70, 100, BLUE, null]], [[0, 50, BLUE, null], [70, 100, BLUE, null]]]);
  assert.deepEqual(show.pasteCopy(full, copy, 50, 1, 100).rows[0], [[0, 100, BLUE, null]]);
  assert.deepEqual(show.pasteCopy(track([[], []]), copy, -5, 1, 100).rows, [[], [[0, 5, RED, null]]]);
});

test("copies can be turned around, stretched and recoloured", () => {
  const copy = show.copyBox(track([[[0, 20, RED, BLUE]], [[50, 100, BLACK, RED]]], { brightness: [[0, 10], [99, 90]] }), box(0, 100, 0, 2));
  assert.deepEqual(show.mirrorCopy(copy).rows, [[[50, 100, BLACK, RED]], [[0, 20, RED, BLUE]]]);
  const back = show.reverseCopy(copy);
  assert.deepEqual([back.rows[0], back.points], [[[80, 100, BLUE, RED]], [[0, 90], [99, 10]]]);
  assert.deepEqual(show.reverseCopy(back), copy);
  assert.deepEqual(show.stretchCopy(copy, 50).rows[1], [[25, 50, BLACK, RED]]);
  assert.deepEqual(show.recolorCopy(copy, "#00ff00").rows, [[[0, 20, "#00ff00", null]], [[50, 100, BLACK, "#00ff00"]]]);
});

test("beats go on to both ends of the song", () => {
  const grid = { shift: 0, bar: 0, bpm: null };
  assert.deepEqual(show.beatTimes([1, 1.5, 2], grid, 3200), [0, 500, 1000, 1500, 2000, 2500, 3000]);
  assert.deepEqual(show.beatTimes([1, 1.5, 2], { ...grid, shift: 30 }, 2600), [30, 530, 1030, 1530, 2030, 2530]);
  assert.deepEqual(show.beatTimes([1, 1.5], { ...grid, shift: 100, bpm: 60 }, 3200), [100, 1100, 2100, 3100]);
  assert.deepEqual(show.beatTimes([], grid, 1000), []);
});

test("lines are bars, beats or parts of beats", () => {
  const beats = [0, 500, 1000, 1500, 2000, 2500];
  assert.deepEqual(show.gridLines(beats, 4), [0, 2000]);
  assert.deepEqual(show.gridLines(beats, 4, 1), [500, 2500]);
  assert.deepEqual(show.gridLines(beats.slice(0, 3), 0.25), [0, 125, 250, 375, 500, 625, 750, 875, 1000]);
  assert.deepEqual(show.gridLines(beats, 0), []);
  assert.deepEqual([-5, 240, 250, 251, 9000].map((time) => show.snapTo(beats, time)), [0, 0, 0, 500, 2500]);
  assert.equal(show.snapTo([], 12.4), 12);
});

test("a cell is the space between two lines", () => {
  assert.deepEqual(show.cellAt([100, 200, 300], 250, 9, 1000), [200, 300]);
  assert.deepEqual(show.cellAt([100, 200, 300], 200, 9, 1000), [200, 300]);
  assert.deepEqual(show.cellAt([100, 200, 300], 50, 9, 1000), [0, 100]);
  assert.deepEqual(show.cellAt([100, 200, 300], 400, 9, 1000), [300, 1000]);
  assert.deepEqual(show.cellAt([], 400.4, 9, 1000), [400, 409]);
  assert.deepEqual(show.cellAt([], 5000, 9, 1000), [999, 1000]);
});

test("a pulse is bright on each beat and dim before the next", () => {
  const points = show.putPoints([], 1000, 3000, show.pulsePoints([500, 1000, 2000, 3000], 1000, 3000, 90, 20));
  assert.deepEqual([999, 1000, 1750, 1999, 2000, 2999, 3000].map((time) => show.levelAt(points, time)), [100, 90, 20, 20, 90, 20, 100]);
});

test("clearing brightness that says nothing leaves none", () => {
  const points = show.putPoints([], 100, 200, [[100, 50]]);
  const area = box(99, 201, 1, 1);
  assert.deepEqual(show.clearBox(track([[]], { brightness: points }), area).brightness, []);
});

test("a selection repeats every few beats, off the beat if it was", () => {
  const beats = [0, 500, 1000, 1500, 2000, 2500];
  assert.deepEqual(show.repeatTimes(beats, 0, 2, 2500), [1000, 2000]);
  assert.deepEqual(show.repeatTimes(beats, 600, 1, 2200), [1100, 1600, 2100]);
  assert.deepEqual(show.repeatTimes([], 600, 1, 2200), []);
  const once = track([[[0, 100, RED, null]]]);
  assert.equal(show.repeatCopy(once, show.copyBox(once, box(0, 500)), [500, 1000], 3000).rows[0].length, 3);
});

test("a look says what the light shows", () => {
  const effect = { start: 50, end: 60, kind: "white", kelvin: 3000 };
  const each = track([[[0, 100, BLACK, BLUE]], []], { background: RED, effects: [effect], brightness: [[0, 0 + 20]] });
  assert.deepEqual(show.lookAt(each, 100), { effect: null, colors: [RED, RED], level: 20 });
  assert.deepEqual(show.lookAt(each, 50), { effect, colors: ["#000080", RED], level: 20 });
});

test("undoing goes back, and a slider counts once", () => {
  const history = new show.Edits("a");
  assert.equal(history.undo(), false);
  history.push("b");
  history.push("c", "slider");
  history.push("d", "slider");
  history.push("e", "slider 2");
  assert.ok(history.undo() && history.now === "d");
  assert.ok(history.undo() && history.now === "b");
  assert.ok(history.redo() && history.now === "d");
  history.push("f");
  assert.equal(history.redo(), false);
  assert.ok(history.undo() && history.undo() && history.undo() && history.now === "a");
});

test("times are readable", () => {
  assert.deepEqual([0, 64250, 59999, 600000, -5].map(show.timeText), ["0:00.00", "1:04.25", "1:00.00", "10:00.00", "0:00.00"]);
});
