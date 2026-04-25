#!/usr/bin/env python3
"""Convert PDF pages to optimized JPEG images for transcription.

Converts each page of a scanned PDF directly to a resized JPEG,
skipping any intermediate PNG step. Designed to produce images
small enough for AI context windows (~300-500 KB each).

Dependencies:
  - pdf2image (pip install pdf2image)
  - Pillow (pip install Pillow)
  - poppler (brew install poppler / apt install poppler-utils)
"""

import argparse
import os
import sys

def check_dependencies():
    try:
        from pdf2image import convert_from_path
        from PIL import Image
    except ImportError as e:
        module = str(e).split("'")[1] if "'" in str(e) else str(e)
        print(f"Error: Missing Python dependency: {module}", file=sys.stderr)
        print("Install with: pip install pdf2image Pillow", file=sys.stderr)
        sys.exit(1)

    # Check for poppler
    import shutil
    if not shutil.which("pdftoppm"):
        print("Error: poppler not found (pdftoppm not in PATH).", file=sys.stderr)
        print("Install with: brew install poppler (macOS) or apt install poppler-utils (Linux)", file=sys.stderr)
        sys.exit(1)

def convert_pdf(pdf_path, output_dir, dpi=200, max_dim=2000, quality=85):
    from pdf2image import convert_from_path
    from PIL import Image

    if not os.path.isfile(pdf_path):
        print(f"Error: PDF not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    try:
        pages = convert_from_path(pdf_path, dpi=dpi)
    except Exception as e:
        print(f"Error converting PDF: {e}", file=sys.stderr)
        sys.exit(1)

    if not pages:
        print("Error: PDF has zero pages.", file=sys.stderr)
        sys.exit(1)

    total = len(pages)
    pad = len(str(total))

    for i, page in enumerate(pages, 1):
        w, h = page.size
        if max(w, h) > max_dim:
            ratio = max_dim / max(w, h)
            page = page.resize((int(w * ratio), int(h * ratio)), Image.LANCZOS)

        filename = f"page_{str(i).zfill(pad)}.jpg"
        filepath = os.path.join(output_dir, filename)
        page.save(filepath, "JPEG", quality=quality)
        size_kb = os.path.getsize(filepath) / 1024
        print(f"  [{i}/{total}] {filename} ({size_kb:.0f} KB)")

    print(f"\nConverted {total} pages to {output_dir}/")

def main():
    parser = argparse.ArgumentParser(description="Convert PDF pages to optimized JPEGs")
    parser.add_argument("pdf_path", help="Path to the PDF file")
    parser.add_argument("output_dir", help="Directory to save JPEG images")
    parser.add_argument("--dpi", type=int, default=200, help="Render DPI (default: 200)")
    parser.add_argument("--max-dim", type=int, default=2000, help="Max pixel dimension (default: 2000)")
    parser.add_argument("--quality", type=int, default=85, help="JPEG quality 1-100 (default: 85)")
    args = parser.parse_args()

    check_dependencies()
    convert_pdf(args.pdf_path, args.output_dir, args.dpi, args.max_dim, args.quality)

if __name__ == "__main__":
    main()
