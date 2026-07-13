import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const manifest = JSON.parse(readFileSync(join(root, 'artifact-manifest.json'), 'utf8'));
const forbidden = ['role', 'forge'].join('');

function walk(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const path = join(dir, entry.name);
    return entry.isDirectory() ? walk(path) : [path];
  });
}

const expected = [
  ...manifest.routes,
  ...manifest.source,
  ...manifest.metadata,
  ...manifest.tooling,
  ...manifest.assets,
  ...manifest.downloads.map((item) => item.path)
];

for (const file of expected) {
  const path = join(root, file);
  assert.ok(existsSync(path), `Missing manifest file: ${file}`);
  assert.ok(statSync(path).size > 0, `Empty manifest file: ${file}`);
}

for (const file of walk(root)) {
  const rel = relative(root, file);
  assert.ok(!rel.toLowerCase().includes(forbidden), `Forbidden filename: ${rel}`);
  if (/\.(html|css|js|mjs|md|txt|json|svg|xml)$/i.test(file)) {
    assert.ok(!readFileSync(file, 'utf8').toLowerCase().includes(forbidden), `Forbidden source match: ${rel}`);
  }
  if (/\.pdf$/i.test(file)) {
    const text = execFileSync('pdftotext', [file, '-'], { encoding: 'utf8' });
    const info = execFileSync('pdfinfo', [file], { encoding: 'utf8' });
    assert.ok(!(text + info).toLowerCase().includes(forbidden), `Forbidden PDF match: ${rel}`);
  }
}

for (const item of manifest.downloads) {
  const info = execFileSync('pdfinfo', [join(root, item.path)], { encoding: 'utf8' });
  const pages = Number(info.match(/^Pages:\s+(\d+)/m)?.[1]);
  assert.equal(pages, item.pages, `Wrong page count for ${item.path}`);
}

console.log(`Audit passed: ${expected.length} manifest files, ${manifest.downloads.length} PDFs, 0 forbidden matches.`);
