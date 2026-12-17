"""Write the CSV-dedupe Node program that is this entry's text."""

PROGRAM = """import {readFileSync, writeFileSync, readdirSync, mkdirSync} from 'node:fs';
const arg = process.argv[2];
const input = arg
  ? (arg.endsWith('.in') ? arg : `/input/${arg}.in`)
  : '/input/' + readdirSync('/input').find((name) => name.endsWith('.in'));
const output = process.argv[3] ?? input.replace('/input/', '/output/').replace(/\\.in$/, '.out');
const lines = readFileSync(input, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop();
// One pass: the header always stays; a data row stays only the first
// time its whole line is seen, so original order is preserved.
const seen = new Set();
const kept = [];
for (let i = 0; i < lines.length; i++) {
  const row = lines[i].replace(/\\r$/, '');
  if (i === 0) { kept.push(row); continue; }
  if (!seen.has(row)) { seen.add(row); kept.push(row); }
}
mkdirSync(output.slice(0, output.lastIndexOf('/')), {recursive: true});
writeFileSync(output, kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
