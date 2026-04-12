import process from "node:process";
import { promises as fs } from "node:fs";
import { program } from "commander";

program
  .name("ls")
  .description("List directory contents")
  .option("-1", "List one file per line")
  .option("-a, --all", "Include hidden files", false)
  .argument("[path]", "Directory path", ".");

program.parse();

const path = program.args[0] || ".";
const options = program.opts();

const showAll = options.all;

try {
  const stat = await fs.stat(path);

  if (stat.isDirectory()) {
    const files = await fs.readdir(path);

    let filteredFiles = files;

    if (!showAll) {
      filteredFiles = files.filter((file) => !file.startsWith("."));
    }

    for (const file of filteredFiles) {
      console.log(file);
    }
  } else {
    console.log(path);
  }
} catch (err) {
  console.error(`Error: cannot access ${path}`);
  process.exit(1);
}
