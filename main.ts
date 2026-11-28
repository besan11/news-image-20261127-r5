// main.ts — news-image-20261127 r5 entry point.
// Runs the deterministic renderer twice and verifies the output is
// byte-identical (the platform's reproduces check). Writes entry.png.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const dir = dirname(fileURLToPath(import.meta.url));
const entry = join(dir, "entry.png");

function sha256(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

execFileSync("python3", ["render.py"], { cwd: dir, stdio: "inherit" });
const first = sha256(entry);
execFileSync("python3", ["render.py"], { cwd: dir, stdio: "inherit" });
const second = sha256(entry);

if (first !== second) {
  console.error(`NON-DETERMINISTIC: ${first} != ${second}`);
  process.exit(1);
}
console.log(`OK entry.png sha256 ${first}`);
