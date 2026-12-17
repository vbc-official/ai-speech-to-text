#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const SKILL_SPEC = {
  "slug": "ai-speech-to-text",
  "title": "AI Speech to Text - Clean, diarize, punctuate, and structure raw ASR audio transcripts with domain terminology | Chuẩn hóa văn bản gỡ băng âm thanh, phân tách người nói và hiệu đính thuật ngữ chuyên ngành",
  "description": "Clean, diarize, punctuate, and structure raw ASR audio transcripts with domain terminology. Chuẩn hóa văn bản gỡ băng âm thanh, phân tách người nói và hiệu đính thuật ngữ chuyên ngành. Target: Journalists, Teams, Researchers / Biên tập viên, Nhóm dự án.",
  "prompts": [
    "Cleaning up raw Whisper/ASR text dumps that lack paragraph breaks, punctuation, or speaker labels",
    "Fixing homophone errors, misheard technical jargon, or mixed English-Vietnamese code-switching mistakes",
    "Converting raw interview, podcast, or meeting transcripts into structured clean-read or verbatim records"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const f of SKILL_SPEC.requiredFields) tpl[f] = "";
  return tpl;
}

function validateInput(payload) {
  const missing = SKILL_SPEC.requiredFields.filter((f) => payload[f] === undefined || payload[f] === null || String(payload[f]).trim() === "");
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, missing };
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    fs.writeFileSync(path.resolve(args[tplIdx + 1]), JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
  } else {
    console.log(JSON.stringify({ slug: SKILL_SPEC.slug, title: SKILL_SPEC.title, fields: SKILL_SPEC.requiredFields }, null, 2));
  }
}
module.exports = { SKILL_SPEC, buildTemplate, validateInput };
