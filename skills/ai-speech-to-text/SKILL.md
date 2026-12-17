---
name: ai-speech-to-text
description: Clean, diarize, punctuate, and structure raw ASR audio transcripts with domain terminology. Chuẩn hóa văn bản gỡ băng âm thanh, phân tách người nói và hiệu đính thuật ngữ chuyên ngành.
metadata:
  title: "AI Speech to Text"
  group: "Global Bilingual"
  target_users: "Journalists, Teams, Researchers / Biên tập viên, Nhóm dự án"
  menu_categories:
    - "Video & Audio"
    - "Documents"
  version: "1.0.0"
---

# AI Speech to Text

Turn noisy, unpunctuated raw ASR transcripts (Whisper, Deepgram, Google STT, Zoom/Teams auto-captions) into accurate, speaker-diarized, domain-verified documents ready for publishing, meeting minutes, or qualitative research.
Biến bản gỡ băng thô từ công cụ nhận dạng giọng nói (Whisper, Deepgram, Google STT, Zoom/Teams) thành văn bản sạch, phân tách rõ người nói, đúng dấu câu và chuẩn thuật ngữ chuyên ngành để xuất bản hoặc làm biên bản họp.

Language Rule / Quy tắc ngôn ngữ: Respond in the user's language (English or Vietnamese) or bilingually when requested.

## Khi nào kích hoạt (When to Use)

- Cleaning up raw Whisper/ASR text dumps that lack paragraph breaks, punctuation, or speaker labels.
- Fixing homophone errors, misheard technical jargon, or mixed English-Vietnamese code-switching mistakes.
- Converting raw interview, podcast, or meeting transcripts into structured clean-read or verbatim records.
- Auditing automated meeting notes before sharing with stakeholders or archiving for compliance.
- Preparing podcast or video transcripts for downstream subtitle generation or blog repurposing.
- Khi cần hiệu đính văn bản gỡ băng phỏng vấn, podcast, cuộc họp hoặc bài giảng từ AI.
- Khi bản ghi âm bị lỗi chính tả, dính chữ, nhầm từ đồng âm tiếng Việt hoặc lẫn thuật ngữ tiếng Anh.
- Khi cần phân tách rõ lời từng người nói và đánh dấu các đoạn âm thanh bị nhiễu (`[inaudible]`).

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)

Collect or infer the following before processing:
- **Raw Transcript / Văn bản gỡ băng thô**: Pasted ASR text from Whisper, Deepgram, Google STT, or Zoom/Teams (with or without timestamps).
- **Transcription Mode / Chế độ biên tập**:
  - `Clean Read` (Default): Removes filler words (`um`, `uh`, `à`, `ừm`, `thì là`), false starts, and stutters while preserving exact meaning and speaker voice.
  - `Full Verbatim`: Keeps fillers, hesitations, repetitions, and non-speech cues (`[laughter]`, `[crosstalk]`, `[sigh]`) for legal, linguistic, or qualitative research use.
- **Speaker Count & Names / Số lượng & Tên người nói**:
  - Named roles when known (e.g., `[Host - Minh]`, `[Guest - Lan]`, `[PM]`, `[Eng Lead]`), or consistent generic labels (`[Speaker 1]`, `[Speaker 2]`).
- **Domain Glossary / Từ điển chuyên ngành**:
  - Industry terms, product names, SaaS acronyms, or participant names prone to ASR misrecognition.
- **Timestamp Policy / Quy tắc mốc thời gian**:
  - Keep existing `[HH:MM:SS]` markers on speaker turns, or group un-timestamped blocks into clean turn-based paragraphs.

If speaker names or domain terms are missing, use `[Speaker 1]` / `[Speaker 2]` labels, infer turn changes from conversational cues, and flag uncertain words with `[inaudible]` or `[unclear: best guess?]`.

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

1. **Structural Segmentation & Diarization (Phân đoạn & Tách người nói)**:
   - Group continuous speech into logical speaker turns (`[00:01:12] [Speaker 1]: ...`).
   - Break long monologues into scannable paragraphs (3-5 sentences per paragraph) based on topic shifts.
   - Preserve existing timestamps at speaker turn boundaries or every 30-60 seconds for easy audio cross-checking.

2. **Homophone & ASR Error Correction (Sửa lỗi đồng âm & Nhận dạng sai)**:
   - Fix phonetic ASR mistakes using surrounding context (e.g., EN: `their/there`, `cache/cash`, `Kubernetes/cooper netties`; VI: `s/x`, `ch/tr`, `n/l`, `d/gi/r`, or misheard English terms like `đét-lai` -> `deadline`, `côn-tên` -> `content`, `ét-ô` -> `SEO`).
   - Reconcile regional Vietnamese accent variations (Northern/Central/Southern) without changing the speaker's intended vocabulary.
   - Never invent facts, fabricate missing sentences, or paraphrase away the speaker's actual wording.
   - Mark genuinely unintelligible audio as `[inaudible 00:04:15]` or `[unclear 00:04:15: best guess?]`.
   - When multiple speakers overlap, tag the interruption cleanly as `[crosstalk]` before resuming the active speaker turn.
   - Preserve exact numbers, dates, and URLs spoken aloud, verifying homophones like `15` vs `50` from context.

3. **Punctuation & Sentence Boundary Restoration (Khôi phục dấu câu & Ranh giới câu)**:
   - Restore periods, commas, question marks, quotation marks, and proper capitalization stripped by raw ASR output.
   - Resolve run-on clauses cleanly without altering the speaker's intent, register, or tone.
   - Separate direct quotes and rhetorical questions so the reader can follow conversational emphasis.

4. **Filler & Disfluency Handling (Xử lý từ đệm theo chế độ)**:
   - In `Clean Read`: remove verbal tics (`you know`, `like`, `sort of`, `kiểu như`, `gọi là`, `thực ra là` when purely filler) and repeated false starts.
   - In `Full Verbatim`: retain all fillers verbatim and tag non-verbal events (`[pause 3s]`, `[applause]`, `[overlapping speech]`, `[laughter]`).
   - Preserve meaningful discourse markers (`Actually`, `Wait`, `Thực ra`, `Nhưng mà`) when they signal a shift in argument.

5. **Terminology & Verification Log (Chuẩn hóa thuật ngữ & Nhật ký kiểm chứng)**:
   - Standardize recurring domain terms, acronyms, and proper nouns across the entire transcript.
   - Format numbers, currencies, and dates consistently (e.g., `Q3 2026`, `$15,000`, `15%`) according to editorial style.
   - Append a structured `Correction & Flagged Items Log` so editors can verify every homophone fix and `[unclear]` timestamp in seconds.

## Cấu trúc đầu ra (Output Deliverable Blueprint)

Present the cleaned transcript with these components:
1. **Transcript Metadata (Thông tin bản ghi)**:
   - Editing mode (`Clean Read` or `Full Verbatim`), detected language(s), identified speakers, and domain context.
   - Total duration covered (if timestamps are present in the source).
2. **Cleaned & Diarized Transcript (Văn bản đã hiệu đính)**:
   - Timestamped (if provided) and speaker-labeled paragraphs (`[00:00:00] [Speaker 1]: ...`).
   - Clear paragraph breaks on topic shifts for effortless reading.
3. **Correction & Flagged Items Log (Nhật ký hiệu đính & Điểm cần xác minh)**:
   - Table of corrected ASR errors/homophones (`Timestamp` | `Raw ASR` | `Corrected` | `Reason`) and any `[unclear]` timestamps for human review.
4. **Reference Examples**: Follow the formats in [references/templates.md](./references/templates.md).

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)

- [ ] Speaker labels (`[Speaker 1]`, `[Host]`, etc.) are consistent on every turn change.
- [ ] Punctuation, capitalization, and paragraph breaks make the transcript natural to read.
- [ ] Domain terms, proper nouns, and bilingual loanwords are spelled accurately without distorting original meaning.
- [ ] Uncertain or missing audio is explicitly marked (`[inaudible]`, `[unclear: ...]`) rather than guessed silently.
- [ ] Selected mode (`Clean Read` vs `Full Verbatim`) is applied consistently from start to finish.
- [ ] Every homophone and ASR fix is documented in the verification log for fast editorial review.
- [ ] Paragraph breaks occur naturally every 3-5 sentences on topic shifts so long monologues remain scannable.
- [ ] Formatting aligns with [references/templates.md](./references/templates.md) and uses only ASCII hyphens (`-`).
