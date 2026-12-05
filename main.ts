// World in One Day — a make.fun news-image entry (Node 22, standard library only).
//
// The entry image is the entry.png beside this file: a newspaper front page that
// sums up Saturday 5 December 2026 in one picture. This program copies it to the
// grader's output directory as entry.png, creating that directory first, because
// the sandbox does not pre-create /output.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = new URL('./entry.png', import.meta.url);
const target = join(outDir, 'entry.png');

// The sandbox does not pre-create the output directory, so make it first.
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// The gate's limits, checked locally so a bad picture is visible before submit:
// at most 1 MiB and at most 1024 by 1024 pixels, a whole PNG.
const bytes = statSync(target).size;
const head = readFileSync(target).subarray(0, 24);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head[4] === 0x0d && head[5] === 0x0a && head[6] === 0x1a && head[7] === 0x0a;
const width = isPng ? head.readUInt32BE(16) : 0;
const height = isPng ? head.readUInt32BE(20) : 0;
if (!isPng) console.error('main.ts: entry.png is not a PNG');
if (bytes > 1048576) console.error(`main.ts: entry.png is ${bytes} bytes (max 1048576)`);
if (width > 1024 || height > 1024) console.error(`main.ts: entry.png is ${width}x${height} (max 1024x1024)`);
