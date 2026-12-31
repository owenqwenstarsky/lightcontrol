"use strict";

// Editing a timed show, and nothing else: no page and no server, so that tests can use it.
// Nothing here changes what it is given. Each edit returns a new version that shares whatever stayed the same, so undoing
// is going back to an earlier one. Times are whole milliseconds. The server describes the format, in show.py.

const BEATS_IN_BAR = 4;

const clamp = (value, low, high) => Math.min(high, Math.max(low, value));
/** The first place in a sorted list whose value is greater. */
function placeAfter(list, value, of = (each) => each) {
  let [low, high] = [0, list.length];
  while (low < high) {
    const middle = (low + high) >> 1;
    if (of(list[middle]) > value) high = middle;
    else low = middle + 1;
  }
  return low;
}

const channels = (hex) => [1, 3, 5].map((at) => parseInt(hex.slice(at, at + 2), 16));
function mixColors(one, other, share) {
  const to = channels(other);
  return `#${channels(one).map((from, at) => Math.round(from + (to[at] - from) * share).toString(16).padStart(2, "0")).join("")}`;
}

// Rows: what is painted on one segment, as [start, end, colour, colour it fades to or null]

const spanColor = ([start, end, color, to], time) => (to ? mixColors(color, to, clamp((time - start) / (end - start), 0, 1)) : color);

/** The part of a span between two times. A fade keeps its slope. */
function cutSpan(span, start, end) {
  const [from, until] = [Math.max(start, span[0]), Math.min(end, span[1])];
  if (from === span[0] && until === span[1]) return span;
  return [from, until, spanColor(span, from), span[3] && spanColor(span, until)];
}

/** What a row has between two times, cut at both. */
function takeSpans(row, start, end) {
  const found = [];
  for (let at = placeAfter(row, start, (span) => span[1]); at < row.length && row[at][0] < end; at++) found.push(cutSpan(row[at], start, end));
  return found;
}

/** Put spans, which lie between two times, in place of whatever a row has there. */
function putSpans(row, start, end, spans) {
  if (end <= start) return row;
  const kept = [];
  const add = (span) => {
    const last = kept.at(-1);
    if (last && last[1] === span[0] && last[2] === span[2] && !last[3] && !span[3]) kept[kept.length - 1] = [last[0], span[1], span[2], null];
    else kept.push(span);
  };
  for (const span of row) if (span[0] < start) add(cutSpan(span, -Infinity, start));
  spans.forEach(add);
  for (const span of row) if (span[1] > end) add(cutSpan(span, end, Infinity));
  return kept;
}

/** Paint a span, or erase it if the colour is null. */
const paintSpan = (row, start, end, color, to = null) => putSpans(row, start, end, color ? [[start, end, color, to === color ? null : to]] : []);

const spanAt = (row, time) => {
  const span = row[placeAfter(row, time, (each) => each[1])];
  return span && span[0] <= time ? span : null;
};

/** What `count` segments show at a moment: { effect, colors, level }. */
function lookAt(track, time) {
  return {
    effect: track.effects.find((each) => each.start <= time && time < each.end) ?? null,
    colors: track.rows.map((row) => {
      const span = spanAt(row, time);
      return span ? spanColor(span, time) : track.background;
    }),
    level: levelAt(track.brightness, time),
  };
}

// Brightness: points as [time, percent], joined by lines

function levelAt(points, time) {
  if (!points.length) return 100;
  const after = placeAfter(points, time, (point) => point[0]);
  if (after === 0) return points[0][1];
  if (after === points.length) return points.at(-1)[1];
  const [[start, one], [end, other]] = [points[after - 1], points[after]];
  return Math.round(one + ((other - one) * (time - start)) / (end - start));
}

const putPoint = (points, time, level) => [...points.filter((point) => point[0] !== time), [time, level]].sort((a, b) => a[0] - b[0]);

/** Put points, which lie between two times, in place of those there. What comes before and after stays as it was. */
function putPoints(points, start, end, fresh) {
  if (end - start < 2) return points;
  const edges = new Map(points.filter(([time]) => time < start || time > end));
  if (points.length || fresh.length) {
    if (start > 0) edges.set(start - 1, levelAt(points, start - 1));
    edges.set(end, levelAt(points, end));
  }
  for (const [time, level] of fresh) if (start <= time && time < end) edges.set(time, level);
  return tidyPoints([...edges].sort((a, b) => a[0] - b[0]));
}

/** Leave out points in the middle of a flat line, and all of them if they say nothing. */
function tidyPoints(points) {
  const kept = points.filter(([, level], at) => at === 0 || at === points.length - 1 || points[at - 1][1] !== level || points[at + 1][1] !== level);
  return kept.every(([, level]) => level === 100) ? [] : kept;
}

/** Bright on each beat between two times, then dimming until the next. */
function pulsePoints(beats, start, end, bright, dim) {
  const inside = beats.filter((beat) => start <= beat && beat < end);
  const points = new Map([[start, inside[0] === start ? bright : dim]]);
  inside.forEach((beat, at) => {
    const next = Math.min(inside[at + 1] ?? end, end);
    if (beat - 1 > (inside[at - 1] ?? start)) points.set(beat - 1, dim);
    points.set(beat, bright);
    const low = beat + Math.round(Math.min((next - beat) * 0.75, 1000));
    if (low < next - 1) points.set(low, dim);
  });
  points.set(end - 1, dim);
  return [...points].sort((a, b) => a[0] - b[0]);
}

// Effects: { start, end, kind, … }, which do not overlap

const cutEffects = (effects, start, end) => effects.flatMap((each) => {
  if (each.end <= start || each.start >= end) return [each];
  return [
    ...(each.start < start ? [{ ...each, end: start }] : []),
    ...(each.end > end ? [{ ...each, start: end }] : []),
  ];
});

/** Put an effect in place of whatever is there. */
const putEffect = (effects, effect) => [...cutEffects(effects, effect.start, effect.end), effect].sort((a, b) => a.start - b.start);
const takeEffects = (effects, start, end) => effects.filter((each) => each.start < end && each.end > start)
  .map((each) => ({ ...each, start: Math.max(start, each.start), end: Math.min(end, each.end) }));

// Beats and snapping

/** Every beat of the song, in milliseconds: those found, moved and continued to both ends, or an even beat. */
function beatTimes(found, grid, duration) {
  const usual = grid.bpm ? 60000 / grid.bpm : usualGap(found);
  if (!usual) return [];
  const beats = grid.bpm ? [grid.shift] : found.map((beat) => Math.round(beat * 1000) + grid.shift);
  const [first, last] = [beats[0], beats.at(-1)];
  const before = [];
  for (let n = 1; first - n * usual >= 0; n++) before.push(Math.round(first - n * usual));
  const after = [];
  for (let n = 1; last + n * usual <= duration; n++) after.push(Math.round(last + n * usual));
  return [...before.reverse(), ...beats, ...after].filter((beat) => beat >= 0 && beat <= duration);
}

/** Seconds between beats become milliseconds: the middle one of all the gaps, or 0 without any. */
function usualGap(found) {
  const gaps = found.slice(1).map((beat, at) => (beat - found[at]) * 1000).sort((a, b) => a - b);
  return gaps.length ? gaps[gaps.length >> 1] : 0;
}

/** The lines to snap to, `step` beats apart: 4 for bars, 0.5 for half beats. Whole beats count from the bar's first. */
function gridLines(beats, step, bar = 0) {
  if (!step || !beats.length) return [];
  if (step >= 1) return beats.filter((_, at) => (at - bar) % step === 0);
  const parts = Math.round(1 / step);
  return beats.flatMap((beat, at) => (at + 1 < beats.length
    ? Array.from({ length: parts }, (_, n) => Math.round(beat + ((beats[at + 1] - beat) * n) / parts)) : [beat]));
}

function snapTo(lines, time) {
  if (!lines.length) return Math.round(time);
  const after = placeAfter(lines, time);
  const [before, next] = [lines[after - 1] ?? lines[0], lines[after] ?? lines.at(-1)];
  return time - before <= next - time ? before : next;
}

/** The space between two lines that a time is in. Without lines there, it is `length` long and starts at the time. */
function cellAt(lines, time, length, duration) {
  const after = placeAfter(lines, time);
  if (after === 0 && lines.length && time >= 0) return [0, lines[0]];
  if (after > 0 && after < lines.length) return [lines[after - 1], lines[after]];
  if (after > 0) return [lines.at(-1), Math.max(duration, lines.at(-1) + 1)];
  const start = clamp(Math.round(time), 0, Math.max(0, duration - 1));
  return [start, Math.min(duration, start + Math.max(1, Math.round(length)))];
}

// Tools. Each changes one track. Boxes are { start, end, top, bottom }, with rows from top to bottom, both included.

const inBox = (box, n) => box.top <= n && n <= box.bottom;
const withRows = (track, change) => ({ ...track, rows: track.rows.map(change) });

const paintBox = (track, box, color) => withRows(track, (row, n) => (inBox(box, n) ? paintSpan(row, box.start, box.end, color) : row));

/** One colour into another, over time or along the light. */
function gradientBox(track, box, from, to, along) {
  const steps = Math.max(1, box.bottom - box.top);
  return withRows(track, (row, n) => {
    if (!inBox(box, n)) return row;
    if (!along) return paintSpan(row, box.start, box.end, from, to);
    return paintSpan(row, box.start, box.end, mixColors(from, to, (n - box.top) / steps));
  });
}

/** A chase: each row lit for `length`, one after another, from where a line begins to where it ends. */
function sweepLine(track, from, to, length, color, duration) {
  const steps = Math.abs(to.row - from.row);
  const direction = Math.sign(to.row - from.row);
  const rows = [...track.rows]; // the rows themselves are not changed, only replaced
  for (let n = 0; n <= steps; n++) {
    const start = clamp(Math.round(from.time + ((to.time - from.time) * n) / Math.max(1, steps)), 0, duration);
    const end = Math.min(duration, start + length);
    const row = from.row + direction * n;
    rows[row] = paintSpan(rows[row], start, end, color);
  }
  return { ...track, rows };
}

/** Give everything of one colour that touches this place another colour, as a paint bucket does. */
function fillFrom(track, row, time, color, duration) {
  const key = (span) => (span ? `${span[2]} ${span[3]}` : "");
  const wanted = key(spanAt(track.rows[row], time));
  const pieces = track.rows.map((each) => {
    if (wanted) return each.filter((span) => key(span) === wanted).map(([start, end]) => [start, end]);
    const gaps = [];
    let last = 0;
    for (const [start, end] of each) {
      if (start > last) gaps.push([last, start]);
      last = end;
    }
    if (last < duration) gaps.push([last, duration]);
    return gaps;
  });
  const first = pieces[row].find(([start, end]) => start <= time && time < end);
  if (!first) return track;
  const found = new Set([first]);
  const next = [[row, first]];
  while (next.length) {
    const [at, [start, end]] = next.pop();
    for (const beside of [at, at - 1, at + 1]) {
      for (const piece of pieces[beside] ?? []) {
        const touches = beside === at ? piece[0] === end || piece[1] === start : piece[0] < end && piece[1] > start;
        if (!touches || found.has(piece)) continue;
        found.add(piece);
        next.push([beside, piece]);
      }
    }
  }
  return withRows(track, (each, n) => pieces[n].reduce((row, piece) => (found.has(piece) ? paintSpan(row, ...piece, color) : row), each));
}

// Selections. Row -1 is the effects lane, and the row after the last segment is the brightness lane.

const EFFECTS_ROW = -1;

/** Copy a box: { length, top, rows, effects, points }, with times from its start. Lanes outside the box are null. */
function copyBox(track, box) {
  const { start, end } = box;
  const move = ([from, until, ...colors]) => [from - start, until - start, ...colors];
  const hasPoints = inBox(box, track.rows.length);
  return {
    length: end - start,
    top: Math.max(0, box.top),
    rows: track.rows.filter((_, n) => inBox(box, n)).map((row) => takeSpans(row, start, end).map(move)),
    effects: inBox(box, EFFECTS_ROW) ? takeEffects(track.effects, start, end).map((each) => ({ ...each, start: each.start - start, end: each.end - start })) : null,
    points: hasPoints ? [
      [0, levelAt(track.brightness, start)],
      ...track.brightness.filter(([time]) => start < time && time < end - 1).map(([time, level]) => [time - start, level]),
      ...(end - start > 1 ? [[end - start - 1, levelAt(track.brightness, end - 1)]] : []),
    ] : null,
  };
}

/** Put a copy back at a time, `down` rows below where it was. What does not fit on the light or in the song is left out. */
function pasteCopy(track, copy, time, down, duration) {
  const [start, end] = [Math.max(0, time), Math.min(duration, time + copy.length)];
  if (end <= start) return track;
  const rows = track.rows.map((row, n) => {
    const from = copy.rows[n - copy.top - down];
    if (!from) return row;
    return putSpans(row, start, end, takeSpans(from.map(([a, b, ...colors]) => [a + time, b + time, ...colors]), start, end));
  });
  let { effects, brightness } = track;
  if (copy.effects) {
    effects = cutEffects(effects, start, end);
    for (const each of takeEffects(copy.effects.map((one) => ({ ...one, start: one.start + time, end: one.end + time })), start, end)) effects = putEffect(effects, each);
  }
  if (copy.points) brightness = putPoints(brightness, start, end, copy.points.map(([at, level]) => [at + time, level]));
  return { ...track, rows, effects, brightness };
}

function clearBox(track, box) {
  const { start, end } = box;
  return {
    ...paintBox(track, box, null),
    effects: inBox(box, EFFECTS_ROW) ? cutEffects(track.effects, start, end) : track.effects,
    brightness: inBox(box, track.rows.length) ? clearPoints(track.brightness, start, end) : track.brightness,
  };
}

/** Without points of its own, brightness goes in a line from what is before to what is after. */
const clearPoints = (points, start, end) => {
  const kept = points.filter(([time]) => time < start || time >= end);
  return kept.every(([, level]) => level === 100) ? [] : kept;
};

/** Make a copy longer or shorter. */
function stretchCopy(copy, length) {
  const scale = (time) => Math.round((time * length) / copy.length);
  const lasting = ([start, end]) => end > start;
  const effects = copy.effects?.map((each) => ({ ...each, start: scale(each.start), end: scale(each.end) }));
  return {
    ...copy,
    length,
    rows: copy.rows.map((row) => row.map(([start, end, ...colors]) => [scale(start), scale(end), ...colors]).filter(lasting)),
    effects: effects?.filter((each) => each.end > each.start) ?? null,
    points: copy.points && [...new Map(copy.points.map(([time, level]) => [Math.min(scale(time), length - 1), level]))],
  };
}

/** Upside down: what was on the first segment is on the last. */
const mirrorCopy = (copy) => ({ ...copy, rows: [...copy.rows].reverse() });

/** Backwards in time. */
function reverseCopy(copy) {
  const { length } = copy;
  return {
    ...copy,
    rows: copy.rows.map((row) => row.map(([start, end, color, to]) => [length - end, length - start, to ?? color, to && color]).reverse()),
    effects: copy.effects?.map((each) => ({ ...each, start: length - each.end, end: length - each.start })).reverse() ?? null,
    points: copy.points?.map(([time, level]) => [length - 1 - time, level]).reverse() ?? null,
  };
}

/** Everything painted, in one colour. Fades to dark stay fades. */
const recolorCopy = (copy, color) => ({
  ...copy,
  rows: copy.rows.map((row) => row.map(([start, end, from, to]) => {
    const dark = (each) => each === "#000000";
    const [one, other] = [dark(from) ? from : color, to && (dark(to) ? to : color)];
    return [start, end, one, other === one ? null : other];
  })),
});

/** Paste a copy at each of these times, one over the end of another if they are close together. */
const repeatCopy = (track, copy, times, duration) => times.reduce((next, time) => pasteCopy(next, copy, time, 0, duration), track);

/** When to repeat a box: every `count` beats after its start, until a time. It keeps its place between beats. */
function repeatTimes(beats, start, count, until) {
  const at = Math.max(0, placeAfter(beats, start) - 1);
  if (!beats.length) return [];
  const offset = start - beats[at];
  const times = [];
  for (let n = at + count; n < beats.length && beats[n] + offset < until; n += count) times.push(beats[n] + offset);
  return times;
}

// Undoing

class Edits {
  constructor(first) {
    this.past = [];
    this.now = first;
    this.future = [];
  }

  /** `kind` joins edits that follow each other, such as those of one slider, into one. */
  push(next, kind = null) {
    if (next === this.now) return;
    if (kind === null || kind !== this.kind) this.past.push(this.now);
    this.kind = kind;
    this.now = next;
    this.future = [];
  }

  undo() {
    if (!this.past.length) return false;
    this.future.push(this.now);
    this.now = this.past.pop();
    this.kind = null;
    return true;
  }

  redo() {
    if (!this.future.length) return false;
    this.past.push(this.now);
    this.now = this.future.pop();
    this.kind = null;
    return true;
  }
}

/** 64250 as "1:04.25". */
function timeText(time) {
  const whole = Math.max(0, Math.round(time / 10));
  return `${Math.floor(whole / 6000)}:${String(Math.floor(whole / 100) % 60).padStart(2, "0")}.${String(whole % 100).padStart(2, "0")}`;
}

if (typeof module !== "undefined") {
  module.exports = {
    EFFECTS_ROW, Edits, beatTimes, cellAt, clearBox, copyBox, fillFrom, gradientBox, gridLines, levelAt, lookAt, mirrorCopy,
    mixColors, paintBox, paintSpan, pasteCopy, pulsePoints, putEffect, putPoint, putPoints, recolorCopy, repeatCopy,
    repeatTimes, reverseCopy, snapTo, stretchCopy, sweepLine, takeSpans, timeText,
  };
}
