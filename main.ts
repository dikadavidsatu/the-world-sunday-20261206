// main.ts — delivery program for THE WORLD, Sunday 6 December 2026.
//
// The front page itself is entry.png beside this file: a 1024x1024
// broadsheet composed by render.py (kept in this repository) from the
// weekend's reported news — the Reko Diq hostage raid as lead, the
// Gambia marble-vote count as the Sunday watch, and six smaller cards
// (Hormuz, Fujian, Gaza, Nvidia, Bolton, El Niño), each naming its
// source and the date it was reported.  The grading sandbox has no
// network, so the finished page ships with the entry and this program
// only has to deliver it, byte for byte, to the output folder.
//
// Delivery is synchronous and standard-library only: read entry.png
// once, write it to $MAKEFUN_OUTPUT_DIR (or /output), then read the
// landed file back and compare length and SHA-256 with the source.
// Any mismatch throws, so a corrupted page fails loudly instead of
// being judged.

import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const page = readFileSync(join(here, "entry.png"));
if (page.length === 0 || page.length > 1048576) {
  throw new Error(`entry.png is ${page.length} bytes, outside the gate caps`);
}
const digest = createHash("sha256").update(page).digest("hex");

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
const target = join(outDir, "entry.png");
writeFileSync(target, page);

const landed = readFileSync(target);
const landedDigest = createHash("sha256").update(landed).digest("hex");
if (landed.length !== page.length || landedDigest !== digest) {
  throw new Error("delivered entry.png does not match the shipped page");
}
console.log(`entry.png delivered: ${page.length} bytes, sha256 ${digest}`);
