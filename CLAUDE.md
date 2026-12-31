# Instructions

Make `gemini.md` your set of instructions. (It is in this folder, in lower case.)

The book is a self-contained textbook. It is no longer a transcription, so the scans in `source/` are not the
yardstick any more and need not be checked (user, 2026-12-31).

| Path | What it is |
|---|---|
| `en-linalg-2.tex` | The main file: preamble, title page, list of the chapters |
| `content/00-about-this-book.tex` | What the book is, where it comes from, its conventions |
| `content/NN-*.tex` | The chapters; `NN-*-solutions.tex` holds the solutions to the problem sheets |
| `tools/check.sh` | Checks references, products of representation matrices and the index |
| `en-linalg-2.pdf` | The book, rebuilt with every change |
| `source/`, `exercises/` | Scans of the lecture notes and the problem sheets; only on this machine (gitignored) |

## State of the revision (2026-12-31)

The title page, the contents, the source lines of the exercises and Chapters 1 to 17 follow `gemini.md`. Still
in the old style: Chapters 18 to 28 and `content/00-about-this-book.tex`. For each of these chapters, text and
solutions: read everything, check every proof, rewrite, build, look at the pages. Chapters 5 to 17 are the model.

The page size (A4), the spacing, the heading *Proof*, and the marks Q.E.D. and Solved are those of the Algebra
book (`algebra-1-book-fall-2026/preamble`). The headings keep their hanging indents.

- **Boxes.** The `ainote` boxes become a `lookback` box before the solutions, or ordinary explanation where they
  stand inside the text. `question`, `answer`, `conclusion`, `goals`, `warmup` and `\inlinemetanote` go too. Then
  remove the temporary environment `ainote` from `en-linalg-2.tex`.
- **Solutions** all belong in the `-solutions.tex` file, which starts with the heading and its label.
- **References.** Every chapter has a label `ch:...`; use it instead of "ch. 21". Write "Gaussian elimination" and
  "elementary row operations".
- **Statements without a number** in the lecture (`definition*`, `proposition*`, ...) become lettered ones, see
  section 2 of `gemini.md`. Done in Chapters 12 to 17; still open in Chapters 3, 7, 10 and from 18 on. The titles
  of new statements end in ", beyond the lecture".
- **Notation.** `\subseteq` instead of `\subset`, "codomain" instead of "target", `\chr` for the characteristic,
  no `\operatorname`, no `\germanterm`; `linsys` for systems of equations, `augmatrix` for augmented matrices.
- **Chapter 21:** label the statement on the number of zeros of a polynomial and cite it in Chapter 7.
  **Chapter 25:** the last steps of the solution to Problem Sheet 27 can be shorter (the inverse of A is J A^T J).
- **Missing exercises:** Problem Sheet 28 for Chapter 28 (text in `exercises/`), and exercises for Chapter 26,
  among them a worked singular value decomposition.
- **`00-about-this-book.tex`:** what the book is and where it comes from, the two parts, what the reader should
  know before, the marks ", beyond the lecture" and *Looking back*, why the numbers 10.a and 11.b look like that.
- **At the end:** remove the header comments ("Provenance of the prose", `% Extractor`, `% Creator`) from the
  content files and the last paragraph of `gemini.md`.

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
