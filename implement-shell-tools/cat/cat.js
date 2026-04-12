import process from "node:process";
import { promises as fs } from "node:fs";
import { program } from "commander";

program
  .name("cat")
  .description("Concatenate and print files")
  .option("-n, --number", "Number all lines", false)
  .option("-b, --number-nonblank", "Number non-empty lines", false)
  .argument("<path...>", "The file(s) to read");

program.parse();

const paths = program.args;
if (paths.length === 0) {
  console.error("Please provide at least one file");
  process.exit(1);
}

const options = program.opts();
const showLineNumbers = options.number;
const numberNonEmpty = options.numberNonblank;

let lineNumber = 1;

for (const path of paths) {
  try {
    const content = await fs.readFile(path, "utf-8");
    const lines = content.split("\n");

    for (const line of lines) {
      if (numberNonEmpty) {
        if (line.trim() !== "") {
          console.log(`${lineNumber} ${line}`);
          lineNumber++;
        } else {
          console.log("");
        }
      } else if (showLineNumbers) {
        console.log(`${lineNumber} ${line}`);
        lineNumber++;
      } else {
        console.log(line);
      }
    }
  } catch (err) {
    console.error(`Error reading file: ${path}`);
  }
}
