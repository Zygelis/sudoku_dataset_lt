const path = require("path");
const fs = require("fs");

const repoDir = process.argv[2];
const lang = process.argv[3];

const lib = require(path.join(repoDir, "sudoku.js"));
const sudoku = lib.sudoku || lib;

const promptFile = lang === "lt" ? "prompts/prompt_lt.txt" : "prompts/prompt_en.txt";
const promptPath = path.join(repoDir, promptFile);
const prompt = fs.readFileSync(promptPath, "utf-8").trim();

const pairs = process.argv.slice(4); // easy=200 medium=0 ...

for (const p of pairs) {
  const [difficulty, countStr] = p.split("=");
  const count = parseInt(countStr, 10);

  if (!difficulty || isNaN(count)) {
    console.error(`Invalid arg: ${p}. Use difficulty=count`);
    process.exit(1);
  }

  for (let i = 0; i < count; i++) {
    const puzzle = sudoku.generate(difficulty);
    const solution = sudoku.solve(puzzle);
    console.log(JSON.stringify({ puzzle, solution, difficulty, prompt }));
  }
}