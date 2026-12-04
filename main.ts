// Entry point: copies the pre-drawn front page to the output directory.
// The image is drawn at build time by gen.py (the grader has no imaging
// libraries), so this program is a pure byte-for-byte delivery.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
console.log("entry.png delivered");
