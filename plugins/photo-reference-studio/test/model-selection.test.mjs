import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { mkdtemp, readFile, readdir, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { dirname, join, relative, resolve } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const pluginRoot = join(dirname(fileURLToPath(import.meta.url)), "..");
const repoRoot = join(pluginRoot, "..", "..");
const skillsRoot = join(pluginRoot, "skills");

async function readPluginFile(relativePath) {
  return readFile(join(pluginRoot, relativePath), "utf8");
}

async function filesUnder(dir, pattern) {
  const found = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) found.push(...(await filesUnder(path, pattern)));
    else if (pattern.test(entry.name)) found.push(path);
  }
  return found;
}

// Wording that fixes one model as the plugin's default. A sentence that only names a model is fine.
const modelName = "(?:GPT Image [\\d.]+|gpt_image_\\w+|Seedance [\\d.]+|seedance_\\w+)";
const fixedDefault = [
  new RegExp(`${modelName}[^.\\n]{0,80}\\b(?:remains the default|is the default|as (?:the )?default|by default)\\b`, "i"),
  new RegExp(`\\bdefaults? to\\b[^.\\n]{0,40}${modelName}`, "i"),
  /\bdefault elsewhere\b/i,
  /Default still-image model:/,
  new RegExp(`\\bdefault\\b[^.\\n]{0,60}\\b(?:is|are)\\b[^.\\n]{0,10}${modelName}`, "i"),
  /GPT Image 2\.6[^.\n]{0,80}\b(?:is|as|remains)\b[^.\n]{0,40}\bdefault\b/i,
  /default[^.\n]{0,60}\bis \*{0,2}GPT Image 2\.6/i,
  /Use GPT Image 2\.6 \(`gpt_image_2_6`\) unless/i,
  /keep GPT Image 2\.6/i,
  /default_model:\s*"gpt_image/i,
  /Seedance 2\.5 is the (?:current|first) general-purpose/i,
  /`?seedance_2_[56]`?[^.\n]{0,40}\bis the default\b/i,
];
const fixedDefaultKorean = [
  new RegExp(`${modelName}[^.\\n]{0,30}기본(?:값|으로| 모델| 정책)`),
  /(?:GPT Image [\d.]+|Seedance [\d.]+)을? 기본으로/,
  /기본 정책을 제외/,
  new RegExp(`기본(?:값| 모델)?[은:]\\s*\\*{0,2}${modelName}`),
  /기본값은 GPT Image 2\.6/,
  /GPT Image 2\.6 기본값/,
  /기본 모델은 \*{0,2}GPT Image 2\.6/,
  /GPT Image 2\.6\*{0,2}\(`gpt_image_2_6`\)가 기본/,
  /기본적으로 \*{0,2}GPT Image 2\.6/,
  /기본으로 쓰는 이미지 생성 모델/,
  /기본 모델: GPT Image 2\.6 \(`gpt_image_2_6`\)$/m,
];

test("the detector for fixed-default wording fires on the old sentences and not on the new ones", () => {
  const old = [
    "The default still-image generation and editing model is **GPT Image 2.6**",
    "Use GPT Image 2.6 (`gpt_image_2_6`) unless a scoped override meets that contract.",
    "GPT Image 2.6 remains the default generative still model for new unpinned work",
    "If the trade-off is uncertain, keep GPT Image 2.6.",
    "Seedance 2.5 is the first general-purpose candidate when its live mode fits",
    '  default_model: "gpt_image_2_6"',
    "Default to GPT Image 2.6 when unsure, and fall back to `gpt_image_2_6`.",
    "Seedance 2.6 is the default video model whenever the shot is general.",
    "GPT remains the default elsewhere; do not silently switch on failure.",
    "- Default still-image model: GPT Image 2.6",
    "- Still-image model policy: GPT Image 2.6 (`gpt_image_2_6`) by default",
    "The default image model is `gpt_image_2_6`.",
  ];
  for (const line of old) assert.ok(fixedDefault.some((re) => re.test(line)), `not detected: ${line}`);
  const fine = [
    "These notes apply when GPT Image 2.6 (`gpt_image_2_6`) is the model selected for the asset. It is not a default.",
    "A model the user or an approved brief chose on purpose stays, including GPT Image 2.6 (`gpt_image_2_6`).",
    "the Seedance version the film already uses (`seedance_2_6`, `seedance_2_5`, their Flash variants)",
  ];
  for (const line of fine) assert.ok(!fixedDefault.some((re) => re.test(line)), `false alarm: ${line}`);
  for (const line of [
    "이미지 기본값은 GPT Image 2.6이며",
    "정적 이미지는 GPT Image 2.6을 기본으로 사용합니다.",
    "`gpt_image_2_6` 기본 정책을 제외한 모델명",
    "기본은 GPT Image 2.6입니다.",
  ]) assert.ok(fixedDefaultKorean.some((re) => re.test(line)), `not detected: ${line}`);
  assert.ok(!fixedDefaultKorean.some((re) => re.test("고정된 기본 모델은 없으며, 직접 지정한 모델(예: GPT Image 2.6)은 그대로 씁니다.")));
});

test("the shared still-image contract selects per asset and sets no fixed default", async () => {
  const contract = await readPluginFile(
    "skills/chany-studio/references/image-generation-runtime.md",
  );

  assert.match(contract, /^# Still Image Model Selection$/m);
  assert.match(contract, /the studio has no fixed still-image model/);
  assert.match(contract, /never chosen because it was the previous default, because it is new, or because it is popular/);
  assert.match(contract, /read the host's current catalog, not a remembered list/);
  assert.match(contract, /Do not drop an input to make a model fit/);
  assert.match(contract, /show the chosen model and one plain reason/);
  assert.match(contract, /Do not call a host-selected or hidden model by a name the tool did not confirm/);
  assert.match(contract, /record the model the result reports/);
  assert.match(contract, /Do not run a paid comparison merely to pick a model/);
  // What stays in place for people already working.
  assert.match(contract, /A model the user or an approved brief chose on purpose stays/);
  assert.match(contract, /keep the model those outputs were made with/);
  assert.match(contract, /The scaffold wrote those lines; the user did not choose them/);
  assert.match(contract, /the managed block of its AGENTS\.md, or `default_model` in its campaign state/);
  assert.match(contract, /If the host has no such route, take the candidate that accepts every authority input with the fewest adjustments/);
  assert.match(contract, /after the first accepted result the resolved model is the set's model: corrections and the other assets of that set name it explicitly\./);
  assert.match(contract, /in the approval packet name it as host-selected, with the model the catalog says it resolves to and the date of that read/);
  assert.match(contract, /its `status: default` reads as `per-asset` and `override-approved` as `change-approved`/);
  assert.match(contract, /Do not rewrite existing project records on load/);
  assert.match(contract, /never touches a running job, an approved quote or an accepted asset/);
  // A later change of model keeps its approval and invalidation rules.
  assert.match(contract, /is not by itself permission to switch/);
  assert.match(contract, /Obtain the user's approval before a paid call on the alternate/);
  assert.match(contract, /invalidates the affected quote, paid-generation approval, and creative acceptance record/);
  assert.match(contract, /video, audio, and clip assembly keep their own tools/);
  assert.match(contract, /Higgsfield-specific; do not assume it works on another host/);
  assert.match(contract, /native `4:5` support/);
  assert.match(contract, /they do not make it a default/);
  assert.doesNotMatch(contract, /default still-image generation and editing model is/i);
  for (const field of [
    "selected_model",
    "selection_basis",
    "selection_reason",
    "resolved_model",
    "provider",
    "selection_status",
    "scope",
  ]) {
    assert.match(contract, new RegExp(`^  ${field}:`, "m"));
  }
  assert.match(contract, /read `requested_default` as the selected model of that record/);
});

test("every generative still owner imports the selection contract without naming a default", async () => {
  const owners = [
    "chany-campaign-visual",
    "chany-product-assets",
    "chany-detail-page",
    "chany-ad-creative",
    "chany-image-edit",
    "chany-model-fashion",
    "chany-campaign-video",
    "chany-media-production-loop",
  ];

  for (const owner of owners) {
    const skill = await readPluginFile(`skills/${owner}/SKILL.md`);
    assert.match(
      skill,
      /\.\.\/chany-studio\/references\/image-generation-runtime\.md/,
      `${owner} must import the shared image model contract`,
    );
    assert.match(skill, /no fixed default/, `${owner} must say that no model is fixed`);
    assert.doesNotMatch(skill, /\[image model default\]/, `${owner} still calls the contract a default`);
  }
});

test("video has no fixed model either", async () => {
  const [video, router] = await Promise.all([
    readPluginFile("skills/chany-campaign-video/SKILL.md"),
    readPluginFile("skills/chany-studio/references/latest-model-routing.md"),
  ]);
  assert.match(video, /There is no fixed video model: choose per shot from the live catalog/);
  assert.match(video, /keep the model already used by accepted shots of the same film/);
  assert.match(video, /never a silent quality upgrade/);
  assert.match(router, /there is no fixed default model for stills or for video/);
  assert.match(router, /record the model it resolved to/);
  assert.match(router, /If the host has no such route, take the candidate that fits every required input with the fewest adjustments/);
  assert.match(router, /A model change invalidates the affected quote and approval\./);
  assert.match(router, /Do not use an opaque `image_auto` route as a substitute for a resolved model/);
  for (const id of ["muse_video_2_0", "muse_image_2_0", "seedance_2_6", "kling_4_5_preview", "magi_2", "soul_2", "seedream_5_5", "recraft_v4_1"]) {
    assert.ok(router.includes(id), `live model routing is missing ${id}`);
  }
});

test("no skill, template or reference still states a fixed default model", async () => {
  const stale = [];
  for (const file of await filesUnder(skillsRoot, /\.(md|tmpl|ya?ml|json)$/)) {
    const lines = (await readFile(file, "utf8")).split("\n");
    for (const [index, line] of lines.entries()) {
      // The contract quotes the line an older scaffold wrote, to say how to read it.
      if (/written before 2\.24\.0/.test(line)) continue;
      if (fixedDefault.some((re) => re.test(line))) stale.push(`${relative(repoRoot, file)}:${index + 1}`);
    }
  }
  assert.deepEqual(stale, []);
});

test("project and campaign state record a per-asset selection, with room for a deliberate pin", async () => {
  const files = [
    "skills/chany-project/assets/templates/AGENTS.md.tmpl",
    "skills/chany-project/assets/templates/brief.md.tmpl",
    "skills/chany-project/assets/templates/state.md.tmpl",
  ];
  for (const file of files) {
    const body = await readPluginFile(file);
    assert.match(body, /no fixed default|fixed as a default/i, `${file} must say that no model is fixed`);
    assert.doesNotMatch(body, /gpt_image_2_6/, `${file} must not write a model into a new project`);
  }
  const state = await readPluginFile("skills/chany-studio/references/campaign-state.md");
  assert.match(state, /^still_image_model_policy:\s*$/m);
  assert.match(state, /^  selection: "per-asset"$/m);
  assert.match(state, /^  pinned_model: ""$/m);
  assert.match(state, /^  active_override:/m);
  assert.match(state, /^  override_scope:/m);
});

test("Claude loads the one-tool reference preview before Pinterest discovery", async () => {
  const [config, skill, policy, contract] = await Promise.all([
    readPluginFile(".mcp.claude.json").then(JSON.parse),
    readPluginFile("skills/chany-reference-board/SKILL.md"),
    readPluginFile("skills/chany-reference-board/references/search-policy.md"),
    readPluginFile("skills/chany-reference-board/references/reference-search-mcp-contract.md"),
  ]);

  assert.equal(config.mcpServers["reference-preview"].alwaysLoad, true);
  for (const document of [skill, policy, contract]) {
    assert.match(document, /before (?:searching|the first Pinterest query|discovery)/i);
    assert.match(document, /ToolSearch\(query: "select:fetch_reference_preview_image"\)/);
    assert.match(document, /absent|unavailable|disconnected/i);
  }
});

test("public docs and manifests publish 2.24.0 without a fixed default", async () => {
  const guides = [
    "README.md",
    "plugins/photo-reference-studio/README.md",
    "docs/INSTALL-AND-UPDATE.md",
    "docs/USER-GUIDE.md",
    "docs/TROUBLESHOOTING.md",
  ];
  const more = [
    "docs/GLOSSARY.md",
    "docs/BEGINNER-WORKBOOK.md",
    "docs/PERFORMANCE-ADS.md",
    "docs/REFERENCE-INSERTION-GUIDE.md",
    "docs/REFERENCE-RECOVERY.md",
    "docs/HIGGSFIELD-UPDATES.md",
    "docs/WORK-INSTALL-BEGINNER.md",
  ];
  for (const name of guides) {
    const body = await readFile(join(repoRoot, name), "utf8");
    assert.match(body, /고정된 기본 모델[은이] 없|정해 둔 기본 모델이 없/, `${name} must say that no model is fixed`);
  }
  for (const name of [...guides, ...more]) {
    // The update log keeps its dated entries; only what stands above the 2.18.0 entry speaks for today.
    const body = (await readFile(join(repoRoot, name), "utf8")).split(/^## 2\.18\.0/m)[0];
    for (const re of [...fixedDefaultKorean, ...fixedDefault]) {
      assert.doesNotMatch(body, re, `${name} still states a fixed default`);
    }
  }

  const [claude, codex] = await Promise.all([
    readPluginFile(".claude-plugin/plugin.json").then(JSON.parse),
    readPluginFile(".codex-plugin/plugin.json").then(JSON.parse),
  ]);
  assert.equal(claude.version, "2.24.0");
  assert.match(codex.version, /^2\.24\.0(?:\+codex\.)?/);
  for (const keyword of ["model-selection", "midjourney-v9", "muse-2", "model-prompting"]) {
    assert.ok(claude.keywords.includes(keyword), `Claude manifest keyword ${keyword}`);
  }
  assert.ok(!claude.keywords.includes("gpt_image_2_6"));
  assert.ok(codex.interface.capabilities.includes(
    "Per-asset image and video model selection from the live catalog with no fixed default",
  ));
  assert.ok(codex.interface.capabilities.includes(
    "Model-specific prompt writing for Midjourney V9 and Meta Muse 2",
  ));
  assert.ok(!JSON.stringify(codex).match(/GPT Image 2\.6 default/));
});

test("the model prompting skill is packaged, routed and bounded", async () => {
  const dir = join(skillsRoot, "chany-model-prompting");
  const [skill, yaml, routing, router] = await Promise.all([
    readFile(join(dir, "SKILL.md"), "utf8"),
    readFile(join(dir, "agents", "openai.yaml"), "utf8"),
    readPluginFile("skills/chany-studio/references/routing.md"),
    readPluginFile("skills/chany-studio/references/latest-model-routing.md"),
  ]);

  assert.match(skill, /^---\nname: chany-model-prompting\ndescription: /);
  assert.match(skill, /미드저니 프롬프트/);
  assert.match(skill, /Muse 2 프롬프트/);
  const description = skill.split("\n")[2];
  assert.match(description, /Use when the user asks for a prompt, or the repair of a prompt, for one of these models/);
  assert.match(description, /not for choosing the model, creative direction, making the image or video, or running a paid generation/);
  assert.doesNotMatch(description, /Seedance|Nano Banana/, "the description must not claim models whose production belongs to other skills");
  assert.match(skill, /\.\.\/chany-studio\/references\/beginner-experience\.md\)/);
  assert.match(skill, /There is no fixed default model/);
  assert.match(skill, /return to selection instead of guessing/);
  assert.match(skill, /this plugin has no Midjourney connection/);
  assert.match(skill, /does not claim a generation happened/);
  assert.match(skill, /Never write a parameter the guide marks as unsupported or not found/);
  assert.match(yaml, /^  display_name: "Chany's Model Prompting"$/m);
  assert.match(yaml, /^  short_description: ".+"$/m);
  assert.match(yaml, /^  default_prompt: "\$chany-model-prompting.+"$/m);
  assert.match(yaml, /^  allow_implicit_invocation: true$/m);
  assert.match(routing, /\| `chany-model-prompting` \|/);
  assert.match(router, /prompt wording for a chosen model lives in the one skill `chany-model-prompting`/);

  // Every guide the skill names exists, and every relative link in the skill's own files resolves.
  for (const file of await filesUnder(dir, /\.md$/)) {
    const body = await readFile(file, "utf8");
    for (const [, target] of body.matchAll(/\]\(([^)\s]+)\)/g)) {
      if (/^(https?:|#|mailto:)/.test(target)) continue;
      assert.ok(existsSync(resolve(dirname(file), target.split("#")[0])), `${relative(repoRoot, file)}: missing ${target}`);
    }
  }
  for (const guide of ["references/midjourney-v9.md", "references/muse-2.md"]) {
    assert.ok(skill.includes(`](${guide})`), `SKILL.md does not link ${guide}`);
  }
});

test("the Midjourney V9 guide is dated, sourced, and never puts an unsupported parameter in a prompt", async () => {
  const guide = await readPluginFile("skills/chany-model-prompting/references/midjourney-v9.md");

  assert.match(guide, /Checked 2026-12-19/);
  assert.match(guide, /https:\/\/docs\.midjourney\.com\/hc\/en-us\/articles\/32199405667853-Version/);
  assert.match(guide, /default version on 2026-12-09/);
  assert.match(guide, /4,096 characters/);
  assert.match(guide, /the account is right/);
  for (const flag of ["`--oref` and `--ow`", "`::` multi-prompt weights", "`--q` / `--quality`", "`--turbo`"]) {
    assert.ok(guide.includes(flag), `the guide must list ${flag} as unavailable`);
  }
  const unavailable = guide.slice(guide.indexOf("Not available in V9"), guide.indexOf("## References, editing and upscaling"));
  assert.ok(unavailable.length > 200, "the unavailable list was not found");
  // Outside that list and the not-established notes, no unsupported flag may appear as something to type.
  const blocks = [...guide.matchAll(/```text\n([\s\S]*?)```/g)].map((match) => match[1]);
  assert.ok(blocks.length >= 1, "the guide needs at least one worked prompt shape");
  for (const block of blocks) {
    assert.doesNotMatch(block, /--oref|--ow\b|--cref|--cw\b|--q\b|--quality|--turbo|--style raw|::/, "a worked prompt uses an unsupported parameter");
  }
  // Everywhere outside the unavailable list and the closing notes, an unsupported flag must not appear at all.
  const listStart = guide.indexOf("Not available in V9");
  const listEnd = guide.indexOf("## References, editing and upscaling");
  const notes = guide.indexOf("## Not established on the check date");
  assert.ok(listStart > 0 && listEnd > listStart && notes > listEnd, "the guide's sections moved");
  const usable = guide.slice(0, listStart) + guide.slice(listEnd, notes);
  assert.doesNotMatch(usable, /--oref|--ow\b|--cref|--cw\b|--q\b|--quality|--turbo|--style raw|::/, "an unsupported parameter appears as usable");
  // Inside the unavailable list and the closing notes a flag may be named, but never as something that works.
  for (const line of (guide.slice(listStart, listEnd) + guide.slice(notes)).split("\n")) {
    if (/--oref|--ow\b|--cref|--cw\b|--q\b|--quality|--turbo/.test(line)) {
      assert.doesNotMatch(line, /\b(?:works?|fine|supported in V9|still|(?:may|can) be (?:used|written|added)|use it|add it)\b/i, `an unsupported parameter reads as usable: ${line}`);
    }
  }
  assert.match(guide, /Edit images \("Edit with prompt"\), up to four per prompt/);
  assert.match(guide, /about 2\.5 GPU minutes with Thinking against about 1 without/);
  assert.match(guide, /treat it as redrawn \(a studio caution, not a documented statement\): exact shape, label text and logo are not guaranteed/);
  assert.match(guide, /## Not established on the check date/);
});

test("the Muse 2 guide is dated, sourced, and states the limits that change a plan", async () => {
  const guide = await readPluginFile("skills/chany-model-prompting/references/muse-2.md");

  assert.match(guide, /Checked 2026-12-19/);
  assert.match(guide, /https:\/\/dev\.meta\.ai\/docs\/skills\/muse-video-2-guide\.md/);
  assert.match(guide, /https:\/\/higgsfield\.ai\/blog\/muse-2-0-on-higgsfield/);
  assert.match(guide, /`muse_video_2_0` and `muse_image_2_0`/);
  assert.match(guide, /4–30 seconds, 720p, sound always on/);
  assert.match(guide, /720p is the only resolution on the one host read/);
  assert.match(guide, /https:\/\/dev\.meta\.ai\/docs\/skills\/image-generation\.md/);
  assert.match(guide, /On Higgsfield an extension accepts only the previous video/);
  assert.match(guide, /\*\*\[host\]\*\* On Higgsfield an extension accepts only the previous video/);
  for (const tag of ["**[Meta]**", "**[host]**", "**[catalog]**"]) assert.ok(guide.split(tag).length > 4, `source tag ${tag} is hardly used`);
  // What only the host's tests say must not be presented as Meta's statement.
  for (const hostOnly of [
    "Show emotion through what the face and hands do",
    "Skip quality buzzwords",
    "The prompt's language becomes the spoken language",
    "Name the sounds the audience should hear",
    "Timecodes were followed to within about half a second",
    "Prompt up to 32,000 characters",
  ]) assert.ok(guide.includes(`**[host]** ${hostOnly}`), `host finding lost its source tag: ${hostOnly}`);
  assert.match(guide, /Studio rule: a refused prompt is not reworded to get around the policy/);
  // Two writing rules are the studio's own and must not be credited to Meta.
  assert.match(guide, /^1\. Say who and what is in the scene, where each stands, and where the light comes from\. This is studio practice;/m);
  assert.match(guide, /^4\. Say where the camera stands and whose view it is \(studio practice\)\./m);
  assert.match(guide, /action scenes and handling of objects/);
  assert.match(guide, /Write "no speech" when silence is wanted/);
  assert.match(guide, /The two sources differ here/);
  assert.match(guide, /\.\.\/\.\.\/ai-drama-production\/references\/blender-previz\.md/);
  assert.match(guide, /## Not established on the check date/);
});

test("the request checker reports a model outside its dated snapshot as not covered, not as a failure", async () => {
  const { checkGenerationRequest } = await import("../skills/chany-studio/scripts/check-generation-request.mjs");
  for (const model of ["auto", "muse_video_2_0", "seedance_2_6", "soul_2"]) {
    const result = checkGenerationRequest({ params: { model } });
    assert.equal(result.covered, false, model);
    assert.equal(result.ok, null, `${model}: an unlisted model gets no verdict`);
    assert.equal(result.errors.length, 0, model);
    assert.equal(result.notes.length, 1, model);
    assert.equal(result.submission_allowed, false, model);
    assert.equal(result.runtime_check_required, true, model);
  }
  // No verdict is not a free pass: a missing model and malformed general fields still fail.
  for (const params of [{}, { model: "" }, { model: 7 }, { model: "gpt_image_2_66", count: 99.5 }, { model: "gpt_image_2_66", medias: "oops" },
    { model: "auto", use_unlim: "yes" }, { model: "auto", medias: [{ role: "image_references", value: "https://example.com/a.png" }] }]) {
    const result = checkGenerationRequest({ params });
    assert.equal(result.ok, false, JSON.stringify(params));
    assert.ok(result.errors.length > 0, JSON.stringify(params));
    assert.equal(result.submission_allowed, false);
  }
  const script = fileURLToPath(new URL("../skills/chany-studio/scripts/check-generation-request.mjs", import.meta.url));
  const scratch = await mkdtemp(join(tmpdir(), "checker-"));
  try {
    for (const [params, code] of [[{ model: "auto" }, 3], [{}, 2], [{ model: "gpt_image_2_6" }, 0]]) {
      const file = join(scratch, `request-${code}.json`);
      await writeFile(file, JSON.stringify({ params }));
      assert.equal(spawnSync(process.execPath, [script, file]).status, code, JSON.stringify(params));
    }
  } finally {
    await rm(scratch, { recursive: true, force: true });
  }
  const known = checkGenerationRequest({ params: { model: "gpt_image_2_6", variant: "sunburst" } });
  assert.equal(known.covered, true);
  assert.equal(known.ok, false, "a known model still fails on an option it does not have");
  const ledger = await readPluginFile("skills/chany-studio/references/media-job-ledger.md");
  assert.match(ledger, /^  selected_model: ""$/m);
  assert.match(ledger, /^  selection_basis: /m);
  assert.doesNotMatch(ledger, /requested_default/);
});
