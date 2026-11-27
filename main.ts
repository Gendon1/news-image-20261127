#!/usr/bin/env node
// Copies this repository's entry.png into the output directory named by
// MAKEFUN_OUTPUT_DIR (default /output), creating it if needed, verifies the
// copy is byte-identical to the source, and exits non-zero with a clear
// message if anything is missing or mismatched. Node 22, standard-library-only.
import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const srcImage = new URL('./entry.png', import.meta.url).pathname;
let missing = false;
try {
  statSync(srcImage);
} catch {
  missing = true;
}
if (missing) {
  console.error(`error: ${srcImage} is missing; nothing to deliver`);
  process.exit(1);
}

// Guard: the image must be a whole PNG or JPEG of at most 1 MiB.
const sourceBytes = readFileSync(srcImage);
const isPng = sourceBytes.length > 8 && sourceBytes.subarray(0, 8).equals(
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const isJpeg = sourceBytes.length > 2 && sourceBytes[0] === 0xff && sourceBytes[1] === 0xd8;
if ((!isPng && !isJpeg) || sourceBytes.length > 1048576) {
  console.error(`error: ${srcImage} is not a valid PNG/JPEG within 1 MiB`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const destImage = join(outDir, 'entry.png');
if (destImage === srcImage) {
  console.error('error: output directory resolves to the source directory');
  process.exit(1);
}

copyFileSync(srcImage, destImage);

const copiedBytes = readFileSync(destImage);
if (sourceBytes.length !== copiedBytes.length || !sourceBytes.equals(copiedBytes)) {
  console.error('error: the copy in the output directory does not match the repository image');
  process.exit(1);
}
console.log(`copied entry.png (${sourceBytes.length} bytes) to ${destImage}`);
