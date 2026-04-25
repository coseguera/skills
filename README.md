# Skills

A collection of custom skills for Claude.

## Skills

### [transcribe-handwritten-pdf](./transcribe-handwritten-pdf/)

Transcribe scanned handwritten PDF pages into clean, faithful markdown. Handles reading notes, journal pages, old letters, meeting notes on paper, and mixed typed/handwritten documents.

**Features:**
- One-page-at-a-time transcription for accuracy
- Preserves the writer's formatting, hierarchy, and notation
- Handles crossed-out text, margin notes, tables, and diagrams
- Resumes interrupted transcriptions automatically

**Dependencies:** Python 3, `pdf2image`, `Pillow`, `poppler`
