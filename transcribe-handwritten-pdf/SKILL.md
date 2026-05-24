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
2. **Transcribe** the handwriting faithfully — see anti-hallucination rules below
3. **Append** the transcription to the output markdown file
4. **Verify** — immediately re-view the same page image and compare it line-by-line against what you just appended. If anything was added, dropped, reordered, or paraphrased, fix it before moving on. Do not skip this step.
5. Move to the next page

#### Anti-hallucination rules (critical)

These rules exist because prior runs of this skill have produced fabricated content that looked plausible but was not on the page. Follow them strictly:

- **Transcribe only what your eyes can see on the current page image.** If you cannot see a word, it does not exist. Do not infer, complete, or expand.
- **Do not use prior knowledge of the source material.** If you recognize the book, paper, or topic, ignore that recognition. Your only input is the pixels of the current page. Never fill in "what the author probably meant" or quote remembered passages from the work.
- **Do not smooth or paraphrase.** Keep the writer's exact wording, even if it is ungrammatical, misspelled, or awkward. Misspellings (e.g., "phylosophy", "hapiness", "worthwile") must be preserved.
- **Do not invent structure.** Only add bullets, headings, bold, or italics when the writer's own formatting (underlines, boxes, indentation, arrows, symbols like ▷ ✱ !) clearly indicates it.
- **Never carry content across pages from memory.** When you start a new page, transcribe only what is visible on that page image. If a sentence is mid-thought from the previous page, that is fine — leave it as-is.
- **If you find yourself writing a sentence you did not just read on the page, stop and delete it.** This is the single most common failure mode.
- **When in doubt, use `[illegible]` rather than guessing.** A blank or `[illegible]` is always better than a plausible-sounding fabrication.

### Step 4: Save Output

Save the transcription as a markdown file with the same name as the source PDF but with a `.md` extension, in the same directory as the PDF.

If the output file already exists, ask the user whether to overwrite or append.

### Step 5: Verify and Clean Up

Before deleting the temp directory, perform these validations:

1. **Page count check** — confirm the number of `---` separators in the output file is exactly `(number of non-blank page images) - 1`.
2. **Spot-check re-read** — re-view at least 3 page images chosen at random (or all pages if the document has fewer than 6) and confirm the corresponding section of the markdown matches what is on the page. If any mismatch is found, re-view every page and correct.
3. **Length sanity check** — if any single page's transcription is dramatically longer or shorter than its neighbors without an obvious reason (e.g., a mostly-blank page, or a dense bullet list), re-view that page to confirm it was not padded or truncated.
4. **Tell the user what you verified** — in your final message, state which pages you spot-checked so the user knows the transcription has been validated.

Only after these checks pass:

- Delete the temporary `<pdf_stem>__pages/` directory
- Do NOT delete the original PDF

## Transcription Rules

- **Transcribe exactly what is written** — do not add, remove, or correct words. Preserve misspellings, grammar errors, and informal abbreviations.
- **Do not use prior knowledge of the source material to fill in gaps.** Even if you recognize the book or topic, transcribe only the pixels you can see.
- Use markdown formatting (headings, lists, bold, italic) only when clearly indicated by the writer's formatting (underlines, boxes, indentation, bullets, arrows, symbols).
- Use `[illegible]` for words that cannot be deciphered — prefer this over guessing.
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
