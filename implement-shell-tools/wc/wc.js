import process from "node:process";
import { promises as fs } from "node:fs";
import { program } from "commander";

program
  .name("wc")
  .description("Word, line, and byte count")
  .option("-l, --lines", "Count lines")
  .option("-w, --words", "Count words")
  .option("-c, --bytes", "Count bytes")
  .argument("<paths...", "File to process");

program.parse();

const paths = program.args;
const options = program.opts();

if (paths.length === 0) {
  console.error("Please provide at least one file.");
  process.exit(1);
}

let totalLines = 0;
let totalWords = 0;
let totalBytes = 0;

for (const path of paths) {
  try {
    const content = await fs.readFile(path, "utf-8");

    const lines = content.split("\n").length - 1;
    const words =
      content.trim() === "" ? 0 : content.trim().split(/\s+/).length;
    const bytes = Buffer.byteLength(content, "utf-8");

    totalLines += lines;
    totalWords += words;
    totalBytes += bytes;

    printResult(lines, words, bytes, path, options);
  } catch (err) {
    console.error(`Error reading file: ${path}`);
  }
}

if (paths.length > 1) {
  printResult(totalLines, totalWords, totalBytes, "total", options);
}

function printResult(lines, words, bytes, label, options) {
  if (options.lines) {
    console.log(`${lines} ${label}`);
  } else if (options.words) {
    console.log(`${words} ${label}`);
  } else if (options.bytes) {
    console.log(`${bytes} ${label}`);
  } else {
    console.log(`${lines} ${words} ${bytes} ${label}`);
  }
}
