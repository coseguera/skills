---
name: transcribe-handwritten-pdf
description: Transcribe scanned handwritten PDF pages into clean markdown. Use when asked to transcribe, read, or extract text from a scanned or handwritten PDF. Trigger this skill whenever the user mentions handwritten notes, scanned documents, old letters, journal pages, meeting notes on paper, or any PDF that contains images of handwriting rather than selectable text — even if they just say "can you read this" or "what does this say" while referencing a PDF. Also trigger for mixed documents that contain both typed and handwritten content.
allowed-tools: shell
---

# Transcribe Handwritten PDF

Transcribe scanned handwritten pages from a PDF into clean, faithful markdown.

## Dependencies

- Python 3 with `pdf2image` and `Pillow` (`pip install pdf2image Pillow`)
- `poppler` system package (`brew install poppler` on macOS, `apt install poppler-utils` on Linux)

## Process

### Step 1: Identify the PDF

Find the PDF file the user wants transcribed. If multiple PDFs exist in the working directory, ask the user which one.

### Step 2: Convert PDF to Images

Run the helper script to convert pages to optimized JPEGs (single step, no intermediate formats):

```bash
python3 <SKILL_DIR>/scripts/pdf_to_images.py "<pdf_path>" "<pdf_stem>__pages"
```

Where `<SKILL_DIR>` is the directory containing this SKILL.md file, and `<pdf_stem>` is the PDF filename without extension. This creates a deterministic, isolated temp directory.

Optional flags: `--dpi 200`, `--max-dim 2000`, `--quality 85` (these are the defaults).

### Step 3: Transcribe — One Page at a Time

Process exactly one page image per turn. Each scanned page image can consume a large number of tokens (often 1000+), so loading multiple pages at once risks exceeding context limits and degrading transcription quality. For each page:

1. **View** the page image
2. **Transcribe** the handwriting faithfully
3. **Append** the transcription to the output markdown file
4. Move to the next page

### Step 4: Save Output

Save the transcription as a markdown file with the same name as the source PDF but with a `.md` extension, in the same directory as the PDF.

If the output file already exists, ask the user whether to overwrite or append.

### Step 5: Verify and Clean Up

- Confirm the number of transcribed pages matches the number of images
- Delete the temporary `<pdf_stem>__pages/` directory
- Do NOT delete the original PDF

## Transcription Rules

- **Transcribe exactly what is written** — do not add, remove, or correct words
- Use markdown formatting (headings, lists, bold, italic) only when clearly indicated by the writer's formatting
- Use `[illegible]` for words that cannot be deciphered
- Use `---` to separate pages (not before the first page or after the last page)
- Ignore blank pages
- Preserve the writer's hierarchy and organization (indentation, grouping, numbering)

### Crossed-out and corrected text

Writers often cross out words and write corrections above or beside them. Represent crossed-out text with strikethrough: `~~crossed out~~`. If a replacement is written nearby, place it immediately after: `~~old word~~ new word`. If text is scribbled out beyond recognition, use `~~[illegible]~~`.

### Tables

Handwritten tables are common in notes and forms. Use markdown table syntax when the structure is clear:

```
| Column A | Column B |
|----------|----------|
| value 1  | value 2  |
```

If the table structure is ambiguous or irregular, describe the layout in brackets: `[table: 3 columns, rows for Name/Date/Amount]` and transcribe the contents as best you can.

### Margin notes and annotations

Transcribe margin notes in brackets at the point in the text they appear to reference: `[margin: remember to check this]`. If the placement is unclear, add them at the end of the relevant paragraph.

### Mixed typed and handwritten content

Some documents contain printed/typed text alongside handwriting. Transcribe both, but note the distinction only if the user asks for it or if it's important for context (e.g., a filled-in form where the form labels are typed and the responses are handwritten).

### Diagrams and drawings

For simple diagrams with clear structure (flowcharts, org charts, simple trees), describe them in brackets: `[diagram: flowchart showing Input → Processing → Output]`. For complex or artistic drawings, use `[drawing: brief description]`. Avoid trying to reproduce diagrams in code unless the user specifically requests it.

## Resuming Interrupted Transcriptions

If a transcription was interrupted (e.g., session ended mid-way):

1. Check how many pages were already transcribed by counting `---` separators in the existing `.md` file (separators + 1 = pages done)
2. Resume from the next page — do not re-transcribe completed pages
3. Continue appending to the existing file
