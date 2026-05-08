#!/usr/bin/env python3
"""Extract readable text from a PDF for systems-paper novelty classification."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Optional


def extract_with_pdftotext(pdf_path: Path, max_pages: Optional[int]) -> Optional[str]:
    executable = shutil.which("pdftotext")
    if not executable:
        return None

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "paper.txt"
        cmd = [executable, "-layout"]
        if max_pages:
            cmd.extend(["-l", str(max_pages)])
        cmd.extend([str(pdf_path), str(output_path)])
        completed = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if completed.returncode != 0:
            return None
        return output_path.read_text(encoding="utf-8", errors="replace")


def extract_with_pymupdf(pdf_path: Path, max_pages: Optional[int]) -> Optional[str]:
    try:
        import fitz  # type: ignore
    except Exception:
        return None

    parts: List[str] = []
    with fitz.open(pdf_path) as doc:
        page_count = min(len(doc), max_pages) if max_pages else len(doc)
        for index in range(page_count):
            parts.append(f"\n\n===== Page {index + 1} =====\n")
            parts.append(doc[index].get_text("text"))
    return "".join(parts)


def extract_with_pypdf(pdf_path: Path, max_pages: Optional[int]) -> Optional[str]:
    try:
        from pypdf import PdfReader  # type: ignore
    except Exception:
        try:
            from PyPDF2 import PdfReader  # type: ignore
        except Exception:
            return None

    reader = PdfReader(str(pdf_path))
    pages = reader.pages[:max_pages] if max_pages else reader.pages
    parts: List[str] = []
    for index, page in enumerate(pages, start=1):
        parts.append(f"\n\n===== Page {index} =====\n")
        parts.append(page.extract_text() or "")
    return "".join(parts)


def normalize_text(text: str) -> str:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    normalized: List[str] = []
    blank_seen = False
    for line in lines:
        if line.strip():
            normalized.append(line)
            blank_seen = False
        elif not blank_seen:
            normalized.append("")
            blank_seen = True
    return "\n".join(normalized).strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract text from a PDF paper.")
    parser.add_argument("pdf", type=Path, help="Path to the PDF file")
    parser.add_argument("-o", "--output", type=Path, help="Write extracted text to this file")
    parser.add_argument("--max-pages", type=int, help="Extract at most this many pages")
    args = parser.parse_args()

    if not args.pdf.exists():
        print(f"PDF not found: {args.pdf}", file=sys.stderr)
        return 2
    if args.max_pages is not None and args.max_pages < 1:
        print("--max-pages must be a positive integer", file=sys.stderr)
        return 2

    for extractor in (extract_with_pdftotext, extract_with_pymupdf, extract_with_pypdf):
        text = extractor(args.pdf, args.max_pages)
        if text and text.strip():
            output = normalize_text(text)
            if args.output:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(output, encoding="utf-8")
            else:
                sys.stdout.write(output)
            return 0

    print(
        "Could not extract text. Install poppler pdftotext, PyMuPDF, pypdf, or PyPDF2; "
        "for scanned PDFs, run OCR first.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
