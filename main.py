"""Write the CSV-dedupe Node program (main.mjs source) to /output/entry.txt."""

ENTRY = r'''import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// One pass per file: split once, keep each whole line's first
// occurrence. Header kept first, so it prints once if repeated.
for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${file}`, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // final-newline artifact
  if (lines.length > 1 && (lines.at(-1) === '' || lines.at(-1) === '\r'))
    lines.pop(); // ignore one trailing empty line
  const seen = new Set(), kept = [];
  for (let i = 0; i < lines.length; i++) {
    let row = lines[i];
    if (row.endsWith('\r')) row = row.slice(0, -1); // CRLF = LF
    const size = seen.size;
    seen.add(row); // one lookup: size grows only if the row is new
    if (seen.size !== size) kept.push(row);
  }
  writeFileSync(`/output/${file.slice(0, -3)}.out`,
    kept.length ? kept.join('\n') + '\n' : '');
}
'''

with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write(ENTRY)
