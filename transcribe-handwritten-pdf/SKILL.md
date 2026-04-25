---
name: transcribe-handwritten-pdf
description: Transcribe scanned handwritten PDF pages into clean markdown. Use when asked to transcribe, read, or extract text from a scanned or handwritten PDF.
allowed-tools: shell
---

# Transcribe Handwritten PDF

Transcribe scanned handwritten pages from a PDF into clean, faithful markdown.

## When to Use

When the user asks to transcribe, read, or extract text from a scanned or handwritten PDF.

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

**CRITICAL: Process exactly ONE page image at a time** to avoid overloading the context window. For each page:

1. **View** the page image
2. **Transcribe** the handwriting faithfully
3. **Append** the transcription to the output markdown file
4. Move to the next page

Do NOT view multiple page images in a single turn.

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
- For diagrams, use Mermaid code blocks if the diagram is clearly identifiable; otherwise describe briefly in brackets like `[diagram: flow chart showing X → Y → Z]`

## Resuming Interrupted Transcriptions

If a transcription was interrupted (e.g., session ended mid-way):

1. Check how many pages were already transcribed by counting `---` separators in the existing `.md` file (separators + 1 = pages done)
2. Resume from the next page — do not re-transcribe completed pages
3. Continue appending to the existing file
