import assert from 'node:assert/strict';
import {mkdtemp, readFile, readdir, rm, writeFile} from 'node:fs/promises';
import {existsSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {dirname, join, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
import test from 'node:test';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const skills = join(root, 'skills');
const py = process.env.CHANY_TEST_PYTHON || 'python3';
const run = args => spawnSync(py, args, {encoding: 'utf8', env: {...process.env, PYTHONDONTWRITEBYTECODE: '1'}});

// Every field document added in 2.23.0, keyed by the skill that owns and links it.
const added = {
  'ai-drama-production': [
    'references/field-craft-gates.md', 'references/field-process.md', 'references/field-camera-and-space.md',
    'references/field-cut-and-edit.md', 'references/field-model-prompts.md', 'references/field-rules.md',
    'references/blender-previz.md', 'references/blender-previz-practice.md', 'references/blender-previz-field-notes.md',
    'references/acting-direction-block.md', 'references/acting-expression-bank.md', 'references/acting-templates.md',
    'references/continuity-order-of-work.md', 'references/continuity-reference-kit.md', 'references/continuity-prompt-skeleton.md',
    'references/midjourney-video.md', 'assets/conti-template.json',
  ],
  'chany-campaign-video': [
    'references/reference-matched-production.md', 'references/reference-shot-match.md', 'references/edit-feedback-and-finish.md',
    'references/review-evidence.md', 'references/edit-checks.md', 'assets/compare.html', 'assets/production-sheet.md',
  ],
  'chany-image-edit': ['references/photo-flatten-composite.md'],
};
const scripts = {
  'ai-drama-production': ['check_conti.py', 'blockout.py', 'previz.py'],
  'chany-campaign-video': ['check_edit.py'],
  'chany-image-edit': ['rectify.py', 'stretch_region.py', 'place.py', 'paste_back.py', 'check.py'],
};
// Private paths and internal skill names must never reach the public package.
const privateMarkers = /\/Users\/|\.moai\/|ref-film-craft|ref-blender-previz|ref-copy-reader|ref-continuity-checker|ref-brand-video/;
// Client, project and character names from the source productions are private, so the list is not kept in
// this public repository (short names are recoverable from a hash, so hashing them here would still publish them).
// Locally it is read from CHANY_PRIVATE_NAMES_FILE, or from the git-ignored .private-names file at the
// repository root: one name per line, Korean or romanised.
const privateNamesFile = process.env.CHANY_PRIVATE_NAMES_FILE || resolve(root, '../../.private-names');
const particle = '(?:으로|에게서|에게|한테|에서|처럼|이랑|하고|은|는|이|가|을|를|의|와|과|도|만|에|야|아|씨|님|로|랑)';
const tail = new RegExp(`^${particle}{0,2}$`);

// Latin words are compared whole (so `char_name` is caught but a longer word containing it is not);
// a Hangul run is compared after up to two trailing particles are removed.
function privateNameIn(text, names) {
  for (const [word] of text.replace(/([a-z])([A-Z])/g, '$1 $2').toLowerCase().matchAll(/[a-z]+/g)) {
    if (names.has(word)) return word;
  }
  for (const [run] of text.matchAll(/[가-힣]+/g)) {
    for (let length = 2; length <= Math.min(6, run.length); length += 1) {
      if (names.has(run.slice(0, length)) && tail.test(run.slice(length))) return run;
    }
  }
  return null;
}

async function textFilesUnder(dir) {
  const found = [];
  for (const entry of await readdir(dir, {withFileTypes: true})) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) found.push(...await textFilesUnder(path));
    else if (/\.(md|json|py|ya?ml|mjs|txt|html)$/.test(entry.name)) found.push(path);
  }
  return found;
}

test('field documents exist, are linked from their owner skill and resolve their own links', async () => {
  for (const [skill, paths] of Object.entries(added)) {
    const owner = await readFile(join(skills, skill, 'SKILL.md'), 'utf8');
    for (const path of paths) {
      const file = join(skills, skill, path);
      assert.ok(existsSync(file), `${skill}: missing ${path}`);
      assert.ok(owner.includes(`](${path})`), `${skill}/SKILL.md does not link ${path}`);
      if (!file.endsWith('.md')) continue;
      const body = await readFile(file, 'utf8');
      for (const [, target] of body.matchAll(/\]\(([^)]+)\)/g)) {
        if (/^(https?:|#|mailto:)/.test(target)) continue;
        assert.ok(existsSync(resolve(dirname(file), target.split('#')[0])), `${path}: missing ${target}`);
      }
    }
  }
});

test('field documents and scripts carry no private paths or internal skill names', async () => {
  for (const [skill, paths] of Object.entries(added)) {
    for (const path of paths) assert.doesNotMatch(await readFile(join(skills, skill, path), 'utf8'), privateMarkers, `${skill}/${path}`);
  }
  for (const [skill, names] of Object.entries(scripts)) {
    for (const name of names) assert.doesNotMatch(await readFile(join(skills, skill, 'scripts', name), 'utf8'), privateMarkers, `${skill}/scripts/${name}`);
  }
  // The owner files that link them and the release notes are scanned too, not only the new files.
  for (const skill of Object.keys(added)) {
    for (const file of await textFilesUnder(join(skills, skill))) assert.doesNotMatch(await readFile(file, 'utf8'), privateMarkers, file);
  }
  // Release notes: this release's entry only, because older published entries name paths they removed.
  const changelog = await readFile(join(root, '../../CHANGELOG.md'), 'utf8');
  const entry = changelog.slice(changelog.indexOf('## 2.23.0'), changelog.indexOf('## 2.22.0'));
  assert.ok(entry.length > 200, 'the 2.23.0 changelog entry was not found');
  assert.doesNotMatch(entry, privateMarkers, 'CHANGELOG.md 2.23.0');
  for (const name of ['README.md', 'docs/INSTALL-AND-UPDATE.md']) {
    assert.doesNotMatch(await readFile(join(root, '../..', name), 'utf8'), privateMarkers, name);
  }
  // The name detector fires on a listed word with and without particles, and stays quiet inside a longer word.
  const probe = new Set(['sample', '보기']);
  assert.equal(privateNameIn('Image reference 3 (char_Sample)', probe), 'sample');
  assert.equal(privateNameIn('charSampleSheet', probe), 'sample');
  assert.equal(privateNameIn('보기가 말한다', probe), '보기가');
  assert.equal(privateNameIn('보기에게는 없다', probe), '보기에게는');
  assert.equal(privateNameIn('samples in the 본보기는 보기판', probe), null);
});

test('changed skills and release notes carry no client, project or character names', async t => {
  if (!existsSync(privateNamesFile)) return t.skip('the private name list is not on this machine');
  const names = new Set((await readFile(privateNamesFile, 'utf8')).split(/\r?\n/).map(line => line.trim().toLowerCase()).filter(Boolean));
  assert.ok(names.size > 0, 'the private name list is empty');
  const files = [join(root, '../../CHANGELOG.md'), join(root, '../../README.md'), join(root, '../../docs/INSTALL-AND-UPDATE.md'),
    join(root, '.claude-plugin/plugin.json'), join(root, '.codex-plugin/plugin.json')];
  for (const skill of Object.keys(added)) files.push(...await textFilesUnder(join(skills, skill)));
  for (const file of files) assert.equal(privateNameIn(await readFile(file, 'utf8'), names), null, file);
});

test('reference-matched production keeps the existing reference boundary', async () => {
  const doc = await readFile(join(skills, 'chany-campaign-video/references/reference-matched-production.md'), 'utf8');
  const owner = await readFile(join(skills, 'chany-campaign-video/SKILL.md'), 'utf8');
  assert.match(doc, /\]\(\.\.\/\.\.\/chany-studio\/references\/video-reference-teardown\.md\)/);
  assert.match(doc, /distinctive sequence of scenes[\s\S]+do not/);
  assert.match(doc, /Rights held[\s\S]+Any other reference[\s\S]+Pacing and grammar by passage only/);
  assert.match(doc, /In the second case there is no cut-for-cut pairing/);
  assert.match(owner, /cut-for-cut pairing is reserved for a model film the user holds rights to/);
  assert.doesNotMatch(owner, /hold up beside one chosen reference film cut for cut/);

  // The companion documents may not widen it: every line that speaks of cut-level pairing names the condition.
  const match = await readFile(join(skills, 'chany-campaign-video/references/reference-shot-match.md'), 'utf8');
  assert.match(match, /Nothing in this document widens what may be taken from a reference/);
  assert.match(match, /never by pairing its cuts with ours/);
  const condition = /rights|our own|ours|guard/i;
  for (const file of await textFilesUnder(join(skills, 'chany-campaign-video'))) {
    const lines = (await readFile(file, 'utf8')).split('\n');
    lines.forEach((line, index) => {
      if (/cut[ -]for[ -]cut|pair(?:ed|ing)? (?:its|the reference's) cuts/i.test(line)) {
        assert.match(line, condition, `${file}:${index + 1} speaks of cut-level pairing without its condition`);
      }
    });
  }
});

test('bundled field scripts parse as Python', () => {
  for (const [skill, names] of Object.entries(scripts)) {
    for (const name of names) {
      const file = join(skills, skill, 'scripts', name);
      const parsed = run(['-c', 'import ast,sys; ast.parse(open(sys.argv[1], encoding="utf-8").read())', file]);
      assert.equal(parsed.status, 0, `${skill}/scripts/${name}: ${parsed.stderr}`);
    }
  }
});

test('conti checker passes the bundled template and rejects a crossed axis', async () => {
  const dir = join(skills, 'ai-drama-production');
  const template = join(dir, 'assets/conti-template.json');
  const conti = JSON.parse(await readFile(template, 'utf8'));
  for (const key of ['aspect', 'people', 'cameras', 'shots', 'room']) assert.ok(key in conti, `template lacks ${key}`);

  const work = await mkdtemp(join(tmpdir(), 'chany-conti-'));
  try {
    const pass = run([join(dir, 'scripts/check_conti.py'), template, '--out', join(work, 'pass.md')]);
    assert.equal(pass.status, 0, pass.stdout + pass.stderr);
    assert.match(await readFile(join(work, 'pass.md'), 'utf8'), /판정: 통과/);

    // Move one single-shot camera to the far side of the line between the two speakers.
    conti.cameras['인물B 단독'].pos = [0.4, 1.8];
    const broken = join(work, 'broken.json');
    await writeFile(broken, JSON.stringify(conti));
    const fail = run([join(dir, 'scripts/check_conti.py'), broken, '--out', join(work, 'fail.md')]);
    assert.equal(fail.status, 1, fail.stdout + fail.stderr);
    assert.match(await readFile(join(work, 'fail.md'), 'utf8'), /180도/);

    // Exit code 1 means a failed cut only; unusable arguments and malformed contis end with 2.
    assert.equal(run([join(dir, 'scripts/check_conti.py'), template, '--out']).status, 2);
    assert.equal(run([join(dir, 'scripts/check_conti.py'), template, '--out', join(work, 'missing', 'a.md')]).status, 2);
    const malformed = join(work, 'malformed.json');
    await writeFile(malformed, JSON.stringify({...conti, people: ['인물A', '인물B']}));
    assert.equal(run([join(dir, 'scripts/check_conti.py'), malformed]).status, 2);
    assert.equal(run([join(dir, 'scripts/previz.py')]).status, 2);
    assert.equal(run([join(dir, 'scripts/blockout.py')]).status, 2);
    const noCast = join(work, 'no-cast.json');
    await writeFile(noCast, JSON.stringify({...conti, shots: conti.shots.map(({who, ...shot}) => shot)}));
    assert.equal(run([join(dir, 'scripts/check_conti.py'), noCast]).status, 2);
  } finally {
    await rm(work, {recursive: true, force: true});
  }
});

test('the skill count and one version are published everywhere', async () => {
  const entries = await readdir(skills, {withFileTypes: true});
  const count = entries.filter(entry => entry.isDirectory() && existsSync(join(skills, entry.name, 'SKILL.md'))).length;
  assert.equal(count, 45);

  const [claude, codex, changelog, drama] = await Promise.all([
    readFile(join(root, '.claude-plugin/plugin.json'), 'utf8').then(JSON.parse),
    readFile(join(root, '.codex-plugin/plugin.json'), 'utf8').then(JSON.parse),
    readFile(join(root, '../../CHANGELOG.md'), 'utf8'),
    readFile(join(skills, 'ai-drama-production/SKILL.md'), 'utf8'),
  ]);
  assert.equal(claude.version, '2.24.0');
  assert.equal(codex.version.split('+')[0], claude.version);
  assert.match(changelog, /^## 2\.24\.0 — /m);
  assert.match(changelog, /^## 2\.23\.0 — /m);
  assert.match(drama, /^  version: "2\.3\.0"$/m);
});

test('paste_back refuses to save when the image model moved the objects', async t => {
  if (run(['-c', 'import numpy, PIL']).status !== 0) return t.skip('Pillow and NumPy are not installed');
  const dir = join(skills, 'chany-image-edit/scripts');
  const work = await mkdtemp(join(tmpdir(), 'chany-paste-'));
  try {
    const make = run(['-c', `
import sys, numpy as np
from PIL import Image
w = sys.argv[1]
rng = np.random.default_rng(7)
Image.fromarray(rng.integers(0, 255, (120, 160, 3), dtype=np.uint8)).save(w + '/obj.png')
Image.new('L', (160, 120), 255).save(w + '/obj_mask.png')
`, work]);
    assert.equal(make.status, 0, make.stderr);
    const placed = join(work, 'place');
    const place = run([join(dir, 'place.py'), placed, '--canvas', '480x320', '--layer', `${join(work, 'obj.png')}:${join(work, 'obj_mask.png')}:160:120:keep`]);
    assert.equal(place.status, 0, place.stderr);
    assert.deepEqual(JSON.parse(await readFile(join(placed, 'layers.json'), 'utf8')), [{mask: 'mask_0.png', mode: 'keep'}]);
    assert.equal(run([join(dir, 'place.py'), placed, '--layer', `${join(work, 'obj.png')}:${join(work, 'obj_mask.png')}:0:0:glow`]).status, 2);

    const shift = run(['-c', `
import sys, numpy as np
from PIL import Image
w = sys.argv[1]
a = np.array(Image.open(w + '/place/canvas.png'))
Image.fromarray(a).save(w + '/same.png')
Image.fromarray(np.roll(a, 6, axis=1)).save(w + '/moved.png')
`, work]);
    assert.equal(shift.status, 0, shift.stderr);

    const kept = run([join(dir, 'paste_back.py'), placed, join(work, 'same.png'), join(work, 'kept.png')]);
    assert.equal(kept.status, 0, kept.stdout + kept.stderr);
    assert.ok(existsSync(join(work, 'kept.png')));

    const moved = run([join(dir, 'paste_back.py'), placed, join(work, 'moved.png'), join(work, 'moved-out.png')]);
    assert.equal(moved.status, 1, moved.stdout + moved.stderr);
    assert.ok(!existsSync(join(work, 'moved-out.png')));
  } finally {
    await rm(work, {recursive: true, force: true});
  }
});

test('check_edit lists what is left to view and tells a mismatch from a failed run', async t => {
  const script = join(skills, 'chany-campaign-video/scripts/check_edit.py');
  const work = await mkdtemp(join(tmpdir(), 'chany-edit-'));
  const edit = {
    fps: '30', size: [320, 180], frames: 120, audio: true,
    shots: [{shot: 'tap', timeline: 0, frames: 36}, {shot: 'wait', timeline: 36, frames: 24}, {shot: 'result', timeline: 60, frames: 60}],
  };
  const save = async (name, value) => {
    const file = join(work, name);
    await writeFile(file, typeof value === 'string' ? value : JSON.stringify(value));
    return file;
  };
  try {
    const plan = await save('edit.json', edit);
    const all = run([script, plan, '--queue-only']);
    assert.equal(all.status, 0, all.stderr);
    const queue = JSON.parse(all.stdout);
    assert.deepEqual(queue.boundaries_to_view, [[35, 36], [59, 60]]);
    assert.deepEqual(queue.to_view[0].sample_frames, [0, 9, 18, 26, 35]);
    assert.equal(queue.visual_status, 'not viewed');
    assert.equal(queue.editorial_verdict, 'not judged');

    // Excluding the middle cut must not invent a transition between its neighbours.
    const partial = JSON.parse(run([script, plan, '--queue-only', '--exclude', 'wait']).stdout);
    assert.deepEqual(partial.to_view.map(row => row.shot), ['tap', 'result']);
    assert.deepEqual(partial.boundaries_to_view, []);

    // A broken edit table is a mismatch (1); an input the check cannot use is a failed run (2).
    const gap = structuredClone(edit); gap.shots[1].timeline = 40;
    const twice = structuredClone(edit); twice.shots[2].shot = 'tap';
    const longer = structuredClone(edit); longer.frames = 121;
    for (const [name, value] of [['gap.json', gap], ['twice.json', twice], ['longer.json', longer]]) {
      assert.equal(run([script, await save(name, value), '--queue-only']).status, 1, name);
    }
    const noSize = structuredClone(edit); delete noSize.size;
    assert.equal(run([script, await save('nosize.json', noSize), '--queue-only']).status, 2);
    assert.equal(run([script, await save('broken.json', '{not json'), '--queue-only']).status, 2);
    assert.equal(run([script, join(work, 'absent.json'), '--queue-only']).status, 2);
    assert.equal(run([script, plan, '--queue-only', '--exclude', 'nope']).status, 2);
    assert.equal(run([script]).status, 2);
    assert.equal(run([script, plan]).status, 2);

    // --out writes a new file and never replaces one.
    const out = join(work, 'queue.json');
    assert.equal(run([script, plan, '--queue-only', '--out', out]).status, 0);
    assert.equal(run([script, plan, '--queue-only', '--out', out]).status, 2);

    const ffmpeg = args => spawnSync('ffmpeg', ['-v', 'error', '-y', ...args], {encoding: 'utf8'});
    if (ffmpeg(['-version']).error || spawnSync('ffprobe', ['-version']).error) {
      t.diagnostic('ffmpeg or ffprobe is not installed: the file checks were not exercised');
      return;
    }
    const tone = hz => ['-f', 'lavfi', '-i', `sine=frequency=${hz}:sample_rate=44100`];
    const picture = ['-f', 'lavfi', '-i', 'testsrc=size=320x180:rate=30'];
    const encode = ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac'];
    const first = join(work, 'v1.mp4');
    const made = ffmpeg([...picture, ...tone(440), '-frames:v', '120', '-shortest', ...encode, first]);
    if (made.status !== 0) {
      t.diagnostic(`ffmpeg could not make the test film: ${made.stderr.trim().slice(-200)}`);
      return;
    }
    const newMusic = join(work, 'v2.mp4');
    assert.equal(ffmpeg(['-i', first, ...tone(880), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-shortest', newMusic]).status, 0);
    const short = join(work, 'short.mp4');
    assert.equal(ffmpeg([...picture, ...tone(440), '-frames:v', '119', '-shortest', ...encode, short]).status, 0);

    const pass = run([script, plan, '--video', first]);
    assert.equal(pass.status, 0, pass.stdout + pass.stderr);
    assert.equal(JSON.parse(pass.stdout).media.listen_status, 'not listened');
    assert.equal(run([script, plan, '--video', short]).status, 1);
    // Only the music changed: the picture stream is the same, the audio stream is not.
    assert.equal(run([script, plan, '--video', newMusic, '--same-video-as', first]).status, 0);
    assert.equal(run([script, plan, '--video', newMusic, '--same-audio-as', first]).status, 1);
    assert.equal(run([script, plan, '--video', first, '--same-audio-as', first]).status, 2);
    assert.equal(run([script, plan, '--video', join(work, 'absent.mp4')]).status, 2);
  } finally {
    await rm(work, {recursive: true, force: true});
  }
});
