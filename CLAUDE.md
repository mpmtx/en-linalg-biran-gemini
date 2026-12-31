# Instructions

Make `gemini.md` your set of instructions. (It is in this folder, in lower case.)

The book is a self-contained textbook. It is no longer a transcription, so the scans in `source/` are not the
yardstick any more and need not be checked (user, 2026-12-31).

| Path | What it is |
|---|---|
| `en-linalg-2.tex` | The main file: preamble, title page, list of the chapters |
| `content/00-about-this-book.tex` | What the book is, where it comes from, its conventions |
| `content/NN-*.tex` | The chapters; `NN-*-solutions.tex` holds the solutions to the problem sheets |
| `content/backmatter.tex` | The end of the book: notes on the German words, glossary, *see* entries of the index, index |
| `content/glossary.tex` | English--German and German--English glossary, **written by `tools/glossary.py`**: add or correct a pair there and run it |
| `tools/check.sh` | Checks references, products of representation matrices and the index |
| `en-linalg-2.pdf` | The book, rebuilt with every change |
| `source/`, `exercises/` | Scans of the lecture notes and the problem sheets; only on this machine (gitignored) |

## State of the book (2026-12-31)

All 29 chapters, their solutions and the page "About This Book" follow `gemini.md`. Chapter 29 (multilinear algebra)
was written on 2026-12-31 from the five scans `source/29.*`; now every scan in `source/` has its chapter. New text is written in the same
way: read everything around it, check every proof, build, look at the pages.

The page (A4, 11pt, margins of 1 inch, header and footer), the spacing, the heading *Proof*, and the marks
Q.E.D. and Solved are those of the Algebra book (`algebra-1-book-fall-2026/preamble`). All headings begin at the
left margin of the text. Every vertical gap is a multiple of the line distance (see "Vertical rhythm" in
`en-linalg-2.tex`), so a different line spacing scales all of them.

## `main` is the only branch

All work lands on `main` directly. GitHub shows `main`, so **the `en-linalg-2.pdf` on the repo page is
whatever the last pushed commit on `main` contains.**

- **Ask me before pushing.** It is not covered by the standing push-after-commit authorization in the global
  notes.
- Pushes to `main` should be fast-forwards. If one is rejected as non-fast-forward, the remote has moved: stop
  and ask, do not force.

## The PDF is a committed build artifact

`en-linalg-2.pdf` is tracked, so it goes stale whenever the sources change without a rebuild. Build with
`latexmk` (configured by `.latexmkrc`) and commit the PDF together with the change that caused it.

To check whether the committed copy matches the sources, compare extracted text rather than bytes: a rebuild
always changes the PDF's embedded timestamp and `/ID`. The `pdftotext` on this machine is Xpdf's, which does
not read a PDF from stdin, so both sides need to be real files:

```bash
git show HEAD:en-linalg-2.pdf > ref.pdf
pdftotext ref.pdf ref.txt && pdftotext en-linalg-2.pdf cur.txt
diff -q ref.txt cur.txt
```

## Editing on this machine

- Git stores the files with LF and may check them out with CRLF (`core.autocrlf`). Scripts that edit the
  sources should read both and write LF.
- `git log -S` is very slow in this repo; use `git log -G <pattern> -- <path>`.
