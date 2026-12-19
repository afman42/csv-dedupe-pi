import os

ENTRY_TEXT = r'''// Fast CSV dedupe: one read, one Set pass, one write. Rows are whole
// lines, so no field parsing: first occurrence wins, order is kept.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';
const ids = process.argv[2]
  ? [process.argv[2].replace(/\.in$/, '')]
  : readdirSync('/input').filter(f => f.endsWith('.in')).map(f => f.slice(0, -3));
mkdirSync('/output', { recursive: true });
for (const id of ids) {
  const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const seen = new Set(), out = [];
  for (let row of lines) {
    if (row.endsWith('\r')) row = row.slice(0, -1);
    if (!seen.has(row)) { seen.add(row); out.push(row); } // header first, once
  }
  writeFileSync(`/output/${id}.out`, out.length ? out.join('\n') + '\n' : '');
}'''


def write_entry():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT)


if __name__ == '__main__':
    write_entry()
