import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const read = (path) => readFileSync(join(root, path), 'utf8');

const requiredFiles = [
  'index.html', 'resume.html', 'cover-letter.html', 'interview-brief.html',
  '90-day-plan.html', 'use-case-canvas.html', 'styles.css', 'brand-tokens.css',
  'app.js', 'use-case-model.js', 'brand-intelligence.md', 'sources.md',
  'artifact-manifest.json', 'campaign-audit.md', 'README.md',
  'assets/brand/k18-logo-purple-dark.png', 'assets/molecular-field.svg',
  'docs/Russell-Dudek-K18-Resume.pdf',
  'docs/Russell-Dudek-K18-Cover-Letter.pdf',
  'docs/Russell-Dudek-K18-Interview-Brief.pdf',
  'docs/Russell-Dudek-K18-90-Day-Plan.pdf',
  'docs/Russell-Dudek-K18-AI-Molecular-Fit-Canvas.pdf'
];

const htmlFiles = ['index.html', 'resume.html', 'cover-letter.html', 'interview-brief.html', '90-day-plan.html', 'use-case-canvas.html'];
const printable = [
  ['resume.html', 'docs/Russell-Dudek-K18-Resume.pdf'],
  ['cover-letter.html', 'docs/Russell-Dudek-K18-Cover-Letter.pdf'],
  ['interview-brief.html', 'docs/Russell-Dudek-K18-Interview-Brief.pdf'],
  ['90-day-plan.html', 'docs/Russell-Dudek-K18-90-Day-Plan.pdf'],
  ['use-case-canvas.html', 'docs/Russell-Dudek-K18-AI-Molecular-Fit-Canvas.pdf']
];

function walk(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const path = join(dir, entry.name);
    return entry.isDirectory() ? walk(path) : [path];
  });
}

test('complete campaign manifest exists and files are non-empty', () => {
  for (const file of requiredFiles) {
    const path = join(root, file);
    assert.ok(existsSync(path), `missing ${file}`);
    assert.ok(statSync(path).size > 0, `empty ${file}`);
  }
});

test('every route carries visible K18 identity and independent-candidate language', () => {
  for (const file of htmlFiles) {
    const source = read(file);
    assert.match(source, /assets\/brand\/k18-logo-purple-dark\.png/);
    assert.match(source, /Independent candidate|Candidate vision by Russell Dudek/i);
    assert.match(source, /not an official K18 publication/i);
  }
});

test('application documents contain the verified contact block', () => {
  for (const file of ['resume.html', 'cover-letter.html']) {
    const source = read(file);
    for (const value of ['Pittsburgh, Pennsylvania', '412.287.8640', 'russelldudek@gmail.com', 'linkedin.com/in/russelldudek', 'russelldudek.github.io/K18/']) {
      assert.ok(source.includes(value), `${file} missing ${value}`);
    }
  }
  assert.ok((read('resume.html').match(/412\.287\.8640/g) || []).length >= 2, 'resume page two needs a repeated contact line');
});

test('resume and cover letter cross-link with deployment-safe relative paths', () => {
  assert.match(read('resume.html'), /href="cover-letter\.html"[^>]*>\s*View Cover Letter/i);
  assert.match(read('cover-letter.html'), /href="resume\.html"[^>]*>\s*View Resume/i);
});

test('every printable route exposes a real PDF download', () => {
  for (const [html, pdf] of printable) {
    const source = read(html);
    assert.ok(source.includes(`href="${pdf}"`) || source.includes(`href="./${pdf}"`), `${html} does not link ${pdf}`);
    assert.match(source, />\s*Download PDF\s*</i);
  }
});

test('candidate vision includes an operable five-bond decision artifact', () => {
  const source = read('index.html');
  assert.equal((source.match(/data-bond=/g) || []).length, 5);
  assert.ok((source.match(/data-scenario=/g) || []).length >= 4);
  assert.match(source, /aria-live="polite"/);
  assert.match(read('app.js'), /evaluateUseCase/);
  assert.match(read('app.js'), /ArrowRight|ArrowLeft/);
});

test('current public facts are sourced and internal workflow ideas are labeled hypotheses', () => {
  const sources = read('sources.md');
  for (const url of [
    'https://www.k18hair.com/pages/our-science',
    'https://www.k18hair.com/pages/careers',
    'https://www.unilever.com/news/press-and-media/press-releases/2026/sharper-focus-and-disciplined-execution-driving-competitive-performance/',
    'https://job-boards.greenhouse.io/k18inc/jobs/5224116008'
  ]) assert.ok(sources.includes(url), `missing source ${url}`);
  assert.match(read('index.html'), /Hypotheses for discovery/i);
});

test('responsive, focus, print, and reduced-motion contracts exist', () => {
  const css = read('styles.css');
  assert.match(css, /@media\s*\(max-width:\s*768px\)/);
  assert.match(css, /@media\s+print/);
  assert.match(css, /prefers-reduced-motion:\s*reduce/);
  assert.match(css, /:focus-visible/);
});

test('resume does not claim unverified platform or framework ownership', () => {
  const resume = read('resume.html');
  for (const term of ['Databricks', 'Azure OpenAI', 'LangGraph', 'CrewAI', 'AutoGen']) {
    assert.ok(!resume.includes(term), `resume contains unverified claim ${term}`);
  }
});

test('generated PDFs have exact page counts and required contact text', () => {
  const counts = new Map([
    ['docs/Russell-Dudek-K18-Resume.pdf', 2],
    ['docs/Russell-Dudek-K18-Cover-Letter.pdf', 1],
    ['docs/Russell-Dudek-K18-Interview-Brief.pdf', 4],
    ['docs/Russell-Dudek-K18-90-Day-Plan.pdf', 2],
    ['docs/Russell-Dudek-K18-AI-Molecular-Fit-Canvas.pdf', 1]
  ]);
  for (const [file, expected] of counts) {
    const info = execFileSync('pdfinfo', [join(root, file)], { encoding: 'utf8' });
    const pages = Number(info.match(/^Pages:\s+(\d+)/m)?.[1]);
    assert.equal(pages, expected, `${file} page count`);
  }
  for (const file of ['docs/Russell-Dudek-K18-Resume.pdf', 'docs/Russell-Dudek-K18-Cover-Letter.pdf']) {
    const text = execFileSync('pdftotext', [join(root, file), '-'], { encoding: 'utf8' });
    for (const value of ['412.287.8640', 'russelldudek@gmail.com', 'linkedin.com/in/russelldudek', 'russelldudek.github.io/K18/']) {
      assert.ok(text.includes(value), `${file} missing ${value}`);
    }
  }
});

test('public tree and PDF text contain zero private system-name matches', () => {
  const forbidden = ['role', 'forge'].join('');
  for (const path of walk(root)) {
    const rel = relative(root, path);
    assert.ok(!rel.toLowerCase().includes(forbidden), `forbidden filename ${rel}`);
    if (/\.(html|css|js|mjs|md|txt|json|svg|xml)$/i.test(path)) {
      assert.ok(!readFileSync(path, 'utf8').toLowerCase().includes(forbidden), `forbidden source match ${rel}`);
    }
    if (/\.pdf$/i.test(path)) {
      const text = execFileSync('pdftotext', [path, '-'], { encoding: 'utf8' });
      const info = execFileSync('pdfinfo', [path], { encoding: 'utf8' });
      assert.ok(!(text + info).toLowerCase().includes(forbidden), `forbidden PDF match ${rel}`);
    }
  }
});
