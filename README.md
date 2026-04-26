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

### [update-llm-wiki](./update-llm-wiki/)

Read source materials — book transcripts, standalone resource articles, and other references — and synthesize them into the LLM Wiki, a structured, cross-referenced knowledge base.

**Features:**
- Synthesizes book summaries and resource articles into wiki pages
- Maintains cross-referenced concept, author, and topic pages
- Automatically updates index, sources registry, and cross-links
- Merges new perspectives into existing pages without overwriting
