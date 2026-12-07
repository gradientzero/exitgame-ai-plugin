#!/usr/bin/env node
// Refreshes the generated part of plugins/exitgame/skills/make-game/library.md from a live
// platform, through its MCP server. How and when: docs/library-index.md.
//
//   EXITGAMES_TOKEN=ege_pat_… node scripts/library-index.mjs --game <codeGameId> [--url <origin>]
//
// --game: any code game the key's user can open (list_assets needs one; with a code game it lists
// only the library). --url: default https://exitgames-editor.com (prod: the library teachers get).
// Writes only between the "generated" markers; the hand-written style notes stay.
import { readFileSync, writeFileSync } from 'node:fs';
import { parseArgs } from 'node:util';

const { values: args } = parseArgs({
  options: {
    url: { type: 'string', default: 'https://exitgames-editor.com' },
    game: { type: 'string' },
    'min-theme': { type: 'string', default: '50' },
  },
});
const token = process.env.EXITGAMES_TOKEN;
if (!token || !args.game) {
  console.error('usage: EXITGAMES_TOKEN=ege_pat_… node scripts/library-index.mjs --game <codeGameId> [--url <origin>]');
  process.exit(2);
}
const file = new URL('../plugins/exitgame/skills/make-game/library.md', import.meta.url);
const START = '<!-- generated:start -->';
const END = '<!-- generated:end -->';

let rpcId = 0;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const RETRIES = 5;
/** The server allows 60 read calls a minute per key: start at most one call every 1.1 s. */
const GAP_MS = 1100;
let nextSlot = 0;
async function throttle() {
  const now = Date.now();
  const slot = Math.max(now, nextSlot);
  nextSlot = slot + GAP_MS;
  await wait(slot - now);
}

/**
 * One MCP tool call. The server is stateless, so no initialize is needed. Retries a busy server
 * (429, 5xx, or a tool's "Something went wrong on the server") with growing waits.
 */
async function call(name, toolArgs) {
  for (let attempt = 1; ; attempt++) {
    try {
      return await callOnce(name, toolArgs);
    } catch (error) {
      if (!error.retry || attempt > RETRIES) {
        throw new Error(`${error.message} (after ${attempt} tries; arguments ${JSON.stringify(toolArgs)})`);
      }
      await wait(error.retryMs ?? 3000 * attempt);
    }
  }
}

/** Throws an Error with `retry: true` when trying again may help. */
async function callOnce(name, toolArgs) {
  const fail = (message, retry) => Object.assign(new Error(`${name}: ${message}`), { retry });
  await throttle();
  const res = await fetch(`${args.url}/mcp`, {
    method: 'POST',
    headers: {
      authorization: `Bearer ${token}`,
      'content-type': 'application/json',
      accept: 'application/json, text/event-stream',
      'mcp-protocol-version': '2025-06-18',
    },
    body: JSON.stringify({ jsonrpc: '2.0', id: ++rpcId, method: 'tools/call', params: { name, arguments: toolArgs } }),
  });
  const body = await res.text();
  if (!res.ok) throw fail(`HTTP ${res.status} ${body.slice(0, 300)}`, res.status === 429 || res.status >= 500);
  // JSON or one server-sent event.
  const json = body.trimStart().startsWith('{') ? body : body.split('\n').find((l) => l.startsWith('data:'))?.slice(5);
  const message = JSON.parse(json);
  if (message.error) throw fail(JSON.stringify(message.error), false);
  const text = message.result?.content?.[0]?.text ?? '';
  if (message.result?.isError) {
    // "Slow down: … Retry in 25 s." names its own wait.
    const seconds = Number(/retry in (\d+) s/i.exec(text)?.[1]);
    const error = fail(text.slice(0, 300), /went wrong on the server|try again|slow down/i.test(text));
    if (seconds) error.retryMs = (seconds + 1) * 1000;
    throw error;
  }
  return JSON.parse(text);
}

/** Runs `jobs` (functions) with at most `limit` at a time. */
async function pool(jobs, limit = 3) {
  const results = [];
  let next = 0;
  let done = 0;
  await Promise.all(
    Array.from({ length: limit }, async () => {
      while (next < jobs.length) {
        const i = next++;
        results[i] = await jobs[i]();
        if (++done % 50 === 0) console.error(`${done} / ${jobs.length}`);
      }
    }),
  );
  return results;
}

const count = async (tagIds) =>
  (await call('list_assets', { gameId: args.game, type: 'image', tagIds })).total.library;

/** Every library item of a type (videos and sounds are few). */
async function all(type) {
  const items = [];
  for (let page = 1; ; page++) {
    const data = await call('list_assets', { gameId: args.game, type, page });
    items.push(...data.assets.filter((a) => a.source === 'library'));
    if (!data.hasNextPage) return items;
  }
}

const tags = (await call('list_asset_tags', { type: 'image' })).groups;
const styles = tags.zeichenstil ?? [];
const kinds = tags.oberkategorien ?? [];
const themes = (tags.thema ?? []).filter((t) => t.count >= Number(args['min-theme']));
const total = (await call('list_assets', { gameId: args.game, type: 'image' })).total.library;

const calls = styles.length * (kinds.length + themes.length);
console.error(`${styles.length} styles × ${kinds.length + themes.length} tags: ${calls} calls, about ${Math.ceil((calls * GAP_MS) / 60000)} min`);
const jobs = styles.flatMap((s) => [...kinds, ...themes].map((t) => async () => [s.label, t.label, await count([s.id, t.id])]));
const matrix = {};
for (const [style, tag, n] of await pool(jobs)) (matrix[style] ??= {})[tag] = n;

const [videos, sounds] = await Promise.all([all('video'), all('audio')]);

const top = (entries, n) =>
  entries
    .filter(([, c]) => c > 0)
    .sort((a, b) => b[1] - a[1])
    .slice(0, n)
    .map(([label, c]) => `${label} ${c}`)
    .join(', ') || 'no style tag';
const row = (cells) => `| ${cells.join(' | ')} |`;
const styleOf = (a) => a.tags.find((t) => t.group === 'zeichenstil')?.label ?? '';
const themesOf = (a) => a.tags.filter((t) => t.group === 'thema').map((t) => t.label).join(', ');
const groupLine = (group) =>
  (tags[group] ?? []).map((t) => `${t.label} (${t.count})`).join(', ');

const out = [
  `Snapshot ${new Date().toISOString().slice(0, 10)} of ${args.url}: ${total} images, ${videos.length} videos, ${sounds.length} sounds.`,
  '',
  '### Drawing styles: what each holds',
  '',
  row(['Style', 'Images', ...kinds.map((k) => k.label), 'Strongest themes (images)']),
  row(['---', '---:', ...kinds.map(() => '---:'), '---']),
  ...styles.map((s) =>
    row([s.label, s.count, ...kinds.map((k) => matrix[s.label][k.label]), top(themes.map((t) => [t.label, matrix[s.label][t.label]]), 6)]),
  ),
  '',
  `### Themes: which styles cover them (themes with at least ${args['min-theme']} images)`,
  '',
  row(['Theme', 'Images', 'Styles with the most (images)']),
  row(['---', '---:', '---']),
  ...themes.map((t) => row([t.label, t.count, top(styles.map((s) => [s.label, matrix[s.label][t.label]]), 4)])),
  '',
  '### Other tag groups (images)',
  '',
  ...Object.keys(tags)
    .filter((g) => !['zeichenstil', 'thema', 'oberkategorien'].includes(g))
    .map((g) => `- **${g}**: ${groupLine(g)}`),
  `- **thema, fewer than ${args['min-theme']} images**: ${(tags.thema ?? []).filter((t) => t.count < Number(args['min-theme'])).map((t) => `${t.label} (${t.count})`).join(', ')}`,
  '',
  '### Videos',
  '',
  ...(videos.length
    ? [row(['Name', 'Style', 'Themes']), row(['---', '---', '---']), ...videos.map((v) => row([v.name, styleOf(v), themesOf(v)]))]
    : ['None.']),
  '',
  '### Sounds',
  '',
  ...(sounds.length
    ? [row(['Name', 'Themes']), row(['---', '---']), ...sounds.map((a) => row([a.name, themesOf(a)]))]
    : ['None yet. Sounds come from a generator the user connected, or from code (Web Audio).']),
];

const doc = readFileSync(file, 'utf8');
const from = doc.indexOf(START);
const to = doc.indexOf(END);
if (from < 0 || to < from) throw new Error(`${file.pathname}: markers ${START} … ${END} not found`);
writeFileSync(file, `${doc.slice(0, from + START.length)}\n\n${out.join('\n')}\n\n${doc.slice(to)}`);
console.error(`Wrote ${file.pathname}`);
