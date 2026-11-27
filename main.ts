// Publish entry.png into the output directory and prove the copy is exact.
// Node 22+, standard library only. Run: node main.ts  (Node 22: node --experimental-strip-types main.ts)
import { readFileSync, writeFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const IMAGE_NAME = "entry.png";

function fail(message: string): never {
  process.stderr.write(`error: ${message}\n`);
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, IMAGE_NAME);
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR || "/output");
const target = join(outDir, IMAGE_NAME);

let original: Buffer;
try {
  original = readFileSync(source);
} catch (err) {
  fail(`cannot read ${source}: ${(err as Error).message}`);
}

try {
  mkdirSync(outDir, { recursive: true });
  writeFileSync(target, original);
} catch (err) {
  fail(`cannot write ${target}: ${(err as Error).message}`);
}

// Verify: on-disk sizes first, then a full byte comparison of what was written.
const srcSize = statSync(source).size;
const dstSize = statSync(target).size;
if (srcSize !== dstSize) {
  fail(`size mismatch: source ${srcSize} bytes, copy ${dstSize} bytes`);
}
const written = readFileSync(target);
if (!original.equals(written)) {
  fail("byte mismatch between source and copy");
}

process.stdout.write(`copied ${IMAGE_NAME} (${dstSize} bytes) to ${target}; verified identical\n`);
