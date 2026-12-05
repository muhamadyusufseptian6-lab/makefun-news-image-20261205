// news-image-20261205 entry (Node 22, standard library only).
// The image is entry.png beside this file; the program copies it to
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs).
// The picture itself is a JPEG named entry.png: the gate tells PNG from
// JPEG by its first bytes, and the name stays entry.png either way.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { closeSync, fstatSync, openSync, readSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

copyFileSync(SRC, DEST);

// The gate's limits, checked here only so a local run warns before submit:
// a whole PNG or JPEG, at most 1 MiB, at most 1024 by 1024 pixels.
for (const line of pictureRefusals(SRC, { maxBytes: 1048576, maxWidth: 1024, maxHeight: 1024 })) {
  console.error(line);
}

/**
 * One line per gate limit the picture at `file` breaks: its byte size, its
 * pixel size read from the PNG IHDR or the JPEG frame header, or neither
 * format at all. Empty when the picture is inside every limit. Reads at
 * most the file's first 4 MiB.
 */
function pictureRefusals(
  file: URL,
  limits: { maxBytes: number; maxWidth: number; maxHeight: number },
): string[] {
  const fd = openSync(file, "r");
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf("/") + 1);
  const size = pictureSize(head);
  const found: string[] = [];
  if (bytes > limits.maxBytes) {
    found.push(`picture cap: ${name} is ${bytes.toLocaleString("en-US")} bytes (max ${limits.maxBytes.toLocaleString("en-US")})`);
  }
  if (size === null) {
    found.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read (by its first bytes, whatever its name says)`);
  } else if (size.width > limits.maxWidth || size.height > limits.maxHeight) {
    found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (max ${limits.maxWidth}x${limits.maxHeight})`);
  } else if (size.width < 1 || size.height < 1) {
    found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (min 1x1)`);
  }
  if (found.length === 0) return [];
  const facts = size === null
    ? `${bytes.toLocaleString("en-US")} bytes`
    : `${bytes.toLocaleString("en-US")} bytes, ${size.width}x${size.height} pixels`;
  return [
    `main.ts: copied ${name} (${facts}), but the gate refuses it (${found.length === 1 ? "1 reason" : `${found.length} reasons`}):`,
    ...found.map((line) => `  ${line}`),
  ];
}

/** A PNG's or a JPEG's width and height from its first bytes, else null. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (
    b.length >= 24 &&
    pngMagic.every((v, i) => b[i] === v) &&
    String.fromCharCode(...b.subarray(12, 16)) === "IHDR"
  ) {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  // A JPEG: walk its segments to the first frame header (SOF0-SOF15,
  // skipping DHT, JPG and DAC markers).
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
