#!/usr/bin/env python3
"""Python CLI runner for ai-speech-to-text."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
