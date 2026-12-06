// ops-today-news entry (Node 22, standard library only).
// The program takes the repository's own entry.png, writes it to
// /output/entry.png, and checks the written bytes match the source exactly,
// printing the sha256 of both so a run can be compared with any other run.
// Outside the grader's sandbox, point MAKEFUN_OUTPUT_DIR at the directory
// that should receive the file, for example:
//   mkdir -p /tmp/out && MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
//
// The picture itself was drawn by draw.py (PIL, pure code drawing) from news
// verified on 6 December 2026; see README.md for the per-story sources.

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

const bytes = readFileSync(source);
// Refuse to ship a file that is not a PNG at all: the gate reads only the
// copied bytes, so a wrong file would silently waste the submission.
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!PNG_MAGIC.every((v, i) => bytes[i] === v)) {
  console.error('source entry.png is not a PNG (bad magic bytes)');
  process.exit(1);
}
const sourceHash = createHash('sha256').update(bytes).digest('hex');
// The gate caps the image at 1 MiB; fail here instead of shipping a file
// the gate would refuse without judging it.
if (bytes.length > 1048576) {
  console.error(`source entry.png is ${bytes.length} bytes, over the 1 MiB gate cap`);
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
writeFileSync(target, bytes);

const copied = readFileSync(target);
const copiedHash = createHash('sha256').update(copied).digest('hex');
if (copiedHash !== sourceHash) {
  console.error(`copy mismatch: source ${sourceHash} != output ${copiedHash}`);
  process.exit(1);
}
console.log(`copy verified byte-identical: entry.png sha256 ${copiedHash} (${bytes.length} bytes)`);
