---
name: update-llm-wiki
description: Update the LLM Wiki from book summary transcripts, standalone resource articles, and other source materials. Use this skill whenever the user wants to update, refresh, or populate their LLM Wiki — including after transcribing a new book, adding a new resource article, when they mention "update the wiki", "add this to the wiki", "process my notes into the wiki", or want to synthesize knowledge from their sources. Also trigger when the user mentions the LLM Wiki, knowledge base, or Karpathy's wiki concept in the context of updating or maintaining it. The wiki lives at resources/llm-wiki/ and sources come from resources/book-summaries/, standalone .md files in resources/, and other future resource directories.
---

# Update LLM Wiki

Read source materials — book transcripts, standalone resource articles, and other references — and synthesize them into the LLM Wiki, a structured, cross-referenced knowledge base the agent maintains.

## Key Principle: Ownership Boundary

The user's notes are read-only. You read from `resources/book-summaries/`, standalone `.md` files in `resources/`, and other source directories, but you only write to `resources/llm-wiki/`. Never modify, move, or delete anything outside `llm-wiki/`.

## Locating the Wiki

The wiki and sources live under the user's notes directory. The typical structure is:

```
<notes-root>/resources/
├── *.md                    ← standalone resource articles (source material)
├── book-summaries/
│   └── <book-slug>/
│       ├── <book-slug>.pdf
│       └── <book-slug>.md      ← transcript you read
└── llm-wiki/               ← wiki output (you write here)
    ├── README.md               ← conventions (read this first!)
    ├── index.md                ← master table of contents
    ├── sources.md              ← registry of all source materials
    ├── books/                  ← synthesized book pages
    ├── concepts/               ← cross-cutting ideas and frameworks
    ├── authors/                ← author pages
    └── topics/                 ← broad thematic groupings
```

If you're unsure where the notes root is, look for a directory containing `resources/llm-wiki/README.md`. Ask the user if you can't find it.

## Process

### Step 1: Read the Wiki README

Always start by reading `llm-wiki/README.md` to refresh yourself on the page conventions (frontmatter format, cross-linking style, category types). The README is the source of truth for how wiki pages should be structured.

### Step 2: Read Current Wiki State

Read `sources.md` to see what's already been processed, and `index.md` to see the current table of contents. This tells you what's new vs. what needs updating.

### Step 3: Identify New or Updated Sources

Scan these locations for source material not yet registered in `sources.md`:

1. **Book summaries** — `book-summaries/*/` directories containing `.md` transcripts
2. **Standalone resource articles** — `.md` files directly in `resources/` (the root level only)

**Exclusions for standalone articles:** Skip these files — they are operational, not content:
- Dotfiles (`.copilot-instructions.md`, `.gitignore`, etc.)
- `README.md`
- Any file inside a subdirectory (`book-summaries/`, `llm-wiki/`, etc.) — those are handled by their own rules or are wiki output

If the user pointed you at a specific source, focus on that one. Otherwise, process all unregistered sources.

### Step 4: Read the Source Material

Read each source fully. As you read, identify:

- **Key ideas and arguments** — the core intellectual content
- **Concepts and frameworks** — named ideas, mental models, techniques (e.g., "Negative Visualization", "Dichotomy of Control", "PARA Method")
- **Author information** — who wrote it, their background if mentioned
- **Themes and topics** — broad categories the content falls under (e.g., "Stoicism", "Philosophy", "Productivity", "Personal Knowledge Management")
- **Connections** — how ideas relate to concepts already in the wiki

Be selective with concept extraction from shorter resource articles — only create concept pages for ideas that are reusable, cross-cutting, or that the user would want to look up later. A brief mention doesn't warrant its own page.

### Step 5: Create or Update Wiki Pages

The pages you create depend on the source type. Standalone resource articles are not books — they don't get book pages, and they only get author pages when authorship is clearly attributed and the author is likely to appear across multiple sources.

#### For book summaries — work through 5a–5d in order:

#### 5a. Book Page (`books/<book-slug>.md`)

Create a synthesized wiki entry — not a copy of the transcript, but a structured summary that distills the key ideas. The book page should be useful to someone who hasn't read the transcript. Include:

- Book title, author, and a one-paragraph overview
- Key ideas organized by theme (use the transcript's own structure as a guide)
- Notable quotes (a few of the most impactful)
- Links to concept pages for major ideas

#### 5b. Concept Pages (`concepts/<concept-slug>.md`)

For each significant concept or framework in the book, create or update a concept page. If the concept already exists (from a previous book), add the new source's perspective to it — this is where cross-referencing shines. A concept page should:

- Define the concept clearly
- Explain how different sources approach it
- Link back to the book pages and to related concepts

Don't create concept pages for trivial or overly specific ideas. Focus on ideas that are reusable, cross-cutting, or that the user would want to look up later.

#### 5c. Author Page (`authors/<author-slug>.md`)

Create or update the author's page with:

- Brief bio (based on what the transcript mentions)
- List of works in the wiki
- Key ideas associated with this author

#### 5d. Topic Pages (`topics/<topic-slug>.md`)

Create or update broad topic pages that group related books and concepts. Topics are like tags — a book might belong to multiple topics. Keep topic pages as curated indexes, not long essays.

#### For standalone resource articles — work through 5e–5f:

#### 5e. Concept Pages

Same as 5b — extract significant concepts and create or update pages in `concepts/`. Resource articles are often shorter than book transcripts, so be more selective: only create concept pages for ideas that are substantive enough to stand on their own and that someone might look up independently.

#### 5f. Topic and Author Pages

Same as 5c and 5d — update topic pages to include the new source, and create or update an author page if the author is clearly identified and relevant (e.g., a well-known thinker whose other works might appear in the wiki).

### Step 6: Update sources.md

Add a row for each newly processed source in the appropriate table. Book summaries go under the "Book Summaries" table; standalone resource articles go under a "Resource Articles" table. Use the same columns for both: source name, path, and date added.

### Step 7: Update index.md

Rebuild the index to reflect all current wiki pages. Keep it organized by category (Books, Concepts, Authors, Topics) with one-line descriptions.

### Step 8: Verify Cross-Links

Do a quick check that links between pages are valid — that the files they point to actually exist. Fix any broken links.

## Page Format

Every wiki page uses this frontmatter structure (see README.md for full details):

```yaml
---
title: "Page Title"
category: book | concept | author | topic
sources:
  - path: ../../book-summaries/<book-slug>/<book-slug>.md
    type: book-summary
  - path: ../../<resource-article>.md
    type: resource-article
related:
  - "[Related Page](../category/slug.md)"
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

Use relative paths for all links. The `sources` field uses paths relative to the wiki page's location.

## Tone and Style

- **Synthesize, don't copy.** Wiki pages should distill and organize knowledge, not reproduce the transcript.
- **Be concise but complete.** Capture the important ideas without padding.
- **Use the author's terminology.** If the book introduces specific terms (like "Negative Visualization"), use them and define them.
- **Cross-reference generously.** The value of a wiki grows with its connections. Link concepts to books, books to authors, concepts to each other.
- **Evolve with new sources.** When a new book touches on an existing concept, update the concept page to include the new perspective. The wiki should get richer over time, not just longer.

## Handling Updates

When processing a source that overlaps with existing wiki content:

- **Don't overwrite** — merge the new information in
- **Add perspectives** — if two books discuss the same concept differently, include both views
- **Update the `updated` date** in frontmatter
- **Add the new source** to the `sources` list in frontmatter
