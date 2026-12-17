# AI Speech to Text

> **EN:** Clean, diarize, punctuate, and structure raw ASR audio transcripts with domain terminology | **VI:** Chuẩn hóa văn bản gỡ băng âm thanh, phân tách người nói và hiệu đính thuật ngữ chuyên ngành
> **Target Users / Đối tượng:** Journalists, Teams, Researchers / Biên tập viên, Nhóm dự án | **Group:** Global Bilingual | **Categories:** `Video & Audio, Documents`

Clean, diarize, punctuate, and structure raw ASR audio transcripts with domain terminology. Chuẩn hóa văn bản gỡ băng âm thanh, phân tách người nói và hiệu đính thuật ngữ chuyên ngành.

---

## When to Use / Khi nào sử dụng

- Cleaning up raw Whisper/ASR text dumps that lack paragraph breaks, punctuation, or speaker labels.
- Fixing homophone errors, misheard technical jargon, or mixed English-Vietnamese code-switching mistakes.
- Converting raw interview, podcast, or meeting transcripts into structured clean-read or verbatim records.
- Auditing automated meeting notes before sharing with stakeholders or archiving for compliance.
- Preparing podcast or video transcripts for downstream subtitle generation or blog repurposing.

## Workflow / Quy trình thực hiện

1. **Structural Segmentation & Diarization (Phân đoạn & Tách người nói)**:
2. **Homophone & ASR Error Correction (Sửa lỗi đồng âm & Nhận dạng sai)**:
3. **Punctuation & Sentence Boundary Restoration (Khôi phục dấu câu & Ranh giới câu)**:
4. **Filler & Disfluency Handling (Xử lý từ đệm theo chế độ)**:
5. **Terminology & Verification Log (Chuẩn hóa thuật ngữ & Nhật ký kiểm chứng)**:

## Inside This Skill / Tài liệu bên trong

- [skills/ai-speech-to-text/SKILL.md](./skills/ai-speech-to-text/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-speech-to-text/references/templates.md](./skills/ai-speech-to-text/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-speech-to-text.git
```

### Antigravity (Plugin)
Copy `ai-speech-to-text/` into your plugins directory / Chép thư mục `ai-speech-to-text/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-speech-to-text\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-speech-to-text/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-speech-to-text/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-speech-to-text/SKILL.md` and bilingual templates in `skills/ai-speech-to-text/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.
3. **5-Language CLI Tooling (`scripts/`):** Ships ready-to-run utilities in **Python, TypeScript, JavaScript, Shell, and PowerShell**.

### Sample Prompts / Câu lệnh mẫu
- *"Cleaning up raw Whisper/ASR text dumps that lack paragraph breaks, punctuation, or speaker labels"*
- *"Fixing homophone errors, misheard technical jargon, or mixed English-Vietnamese code-switching mistakes"*
- *"Converting raw interview, podcast, or meeting transcripts into structured clean-read or verbatim records"*

## Multi-Language CLI Runners (`scripts/`)

| Language | File | Sample Commands |
| :--- | :--- | :--- |
| **Python** | `scripts/run_skill.py` | `python scripts/run_skill.py --template input.json` / `--validate input.json` |
| **TypeScript** | `scripts/skill_runner.ts` | `node scripts/skill_runner.ts --validate input.json` |
| **JavaScript** | `scripts/validate_skill.js` | `node scripts/validate_skill.js --template input.json` |
| **Shell (Bash)** | `scripts/quickstart.sh` | `bash scripts/quickstart.sh --info` |
| **PowerShell** | `scripts/Invoke-Skill.ps1` | `pwsh -File scripts/Invoke-Skill.ps1 -Mode Info` |

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).
