# How this book is written

This is a **self-contained textbook** on linear algebra for first-year students. It grew out of a
transcription of the lectures Linear Algebra I and II (Prof. Dr. Paul Biran, ETH Zurich, fall 2025 and
spring 2026). The transcription is finished: since 2026-12-31 the handwritten notes are no longer the
yardstick (user). **The reader is.** A student who has never seen the notes must be able to read the book
from the first page to the last, and should enjoy it.

You are the author and editor of this textbook. The mathematics has to be right first; after that, every
sentence has to help the reader. The sister book, `algebra-1-book-fall-2026`, follows the same rules
(its `README.md`), so both books read and look alike.

## 1. A self-contained book

- **No talk about the sources in the text:** no notes, scans, lecturer, transcription, official solutions or
  earlier versions ("in the notes", "Prof. Biran writes", "the lecture proves"). *About This Book*
  (`content/00-about-this-book.tex`) is the only place that explains where the book comes from. The names
  of theorems (Cayley-Hamilton, Steinitz) stay, of course.
- **Nothing falls from the sky.** Every notion is defined before it is used. Every step has its reason: a
  reference, a short argument or "by definition". What the reader needs from an earlier chapter is recalled
  in half a sentence, with a `\cref`.
- **No proof uses a later chapter.** A look ahead is welcome as motivation if it says that it is one. A fact
  from analysis is named in the sentence that uses it ("by the Intermediate Value Theorem from analysis").
- **A chapter opens** with one to three short paragraphs under its title: which question it answers, why the
  question matters, what comes out. **It closes**, right before its solutions, with a `lookback` box
  ("Looking back"): what the reader now has and where it will be needed, in a few sentences.
- **Motivation before the definition, an example after it.** Say in words what a formula means. If an idea
  has a picture, draw it (TikZ, in the colors of the preamble) and look at the printed page.
- **No remarks about the text itself** ("it is worth saying why", "easy to read past", "the proof above is
  incomplete"): give the explanation, or repair the text.
- Questions are asked and answered in the running text. The boxes `question` and `answer` are not used any
  more.

## 2. Statements and their numbers

- The numbers of the statements are those of the lecture, by chapter, section letter and position
  (*Theorem 17.a.4*; *Lemma 14.2* in a chapter without sections). They **never shift**. Each file sets its
  format at the top: `\renewcommand{\thetheorem}{17.a.\arabic{theorem}}` and `\setcounter{theorem}{0}`. The
  section letter in the heading and the one in the numbers must agree.
- A statement that has no number in the lecture uses `aitheorem`, `ailemma`, `aiproposition`, `aicorollary` or
  `aidefinition`. These are numbered by letters on a counter of their own (*Lemma 13.A*) and cited with `\cref`
  like all others. There are two kinds:
  - The lecture makes the statement in the running text or orally. It has an ordinary title.
  - The statement is really new. Its title ends in **", beyond the lecture"**:
    `\begin{ailemma}[Associativity of Composition, beyond the lecture]`. The same holds for the titles of new
    sections, examples and exercises. The title says it; the text does not.
- The unnumbered forms `definition*`, `proposition*`, ... are not used: `\cref` would silently print the number
  of the section.
- `remark`, `importantremark`, `notation`, `example`, `summary` and `exercise` have counters of their own, so
  adding one never moves a theorem. `importantremark` is for what the reader must not miss.
- A box earns its place: no box that only repeats the paragraph next to it.
- Labels are descriptive (`prop:unique_solution_criterion`) and stand right after `\begin{...}`. The comment
  with the lecture's number above a statement (`% Prop. (17.d.4)`) stays.
- Titles in `[...]` contain no `\qt`, `\newterm` or other formatting.

## 3. Prose

- The voice of a textbook: "we", not "you". Clear, direct, understated. No slang and no hype (*nice*, *cool*,
  *very rich*, *highly*, *extremely*), no verdicts on difficulty (*clearly*, *obviously*, *easily*,
  *trivially*, *it is easy to see*): say why it holds, or how long the check is. No contractions.
- American spelling (*color*, *center*, *neighboring*), *Lemmas*, no serial comma, singular *data*. No German
  words in the text or the headings.
- **An opening phrase or clause takes a comma:** *For the vector space $K^n$, everything ...*, *If $T$ is
  injective, then ...*; the same after a semicolon, a colon or *and*, *so*, *that* if the phrase is long or
  ends in a formula. No comma if the verb follows at once (*In the middle stands the kernel*).
- A comma after *Hence*, *Thus*, *Therefore*, *So*, *Moreover*, *Conversely*, *Similarly*, *Finally*, *First*,
  *Indeed*, *In particular* at the start of a sentence, and after a *Now* that turns to the next step. No
  comma after the *Then* of a statement or an assumption (*Let $A$ be invertible. Then ...*); a *Then* that
  draws a conclusion becomes *Hence*.
- At most about one sentence per paragraph starts with *So,*. Give the reason in the same sentence
  (*since ...*), or vary.
- **Two formulas never stand side by side:** *For $v \in U$, we have $T(v) = 0$*.
- Words instead of signs in running text: *for all*, *there is*, *implies*, *if and only if*. The signs
  `\forall`, `\exists`, `\implies`, `\iff` belong to displays and to the chapter on logic. No `\implies`
  between two lines of a computation: a sentence does that.
- No comma splices, no dashes as punctuation, no *iff*, *s.t.*, *w.r.t.*
- `\newterm{...}` where a term is defined, `\qt{...}` for quotations and informal names, `\emph` rarely.

## 4. Notation

- `\ell`, never `l`, in formulas. Bases are calligraphic and ordered: `\mathcal{B} = (v_1, \dots, v_n)`.
  Fibonacci sequences are calligraphic too, and their space is `\Fib`.
- **Representation matrix** $[T]_{\mathcal{C}}^{\mathcal{B}}$ of $T \colon V \to W$: on top the basis
  $\mathcal{B}$ of the domain $V$, below the basis $\mathcal{C}$ of the codomain $W$. The inner bases meet in
  a composition, $[S \circ T]_{\mathcal{E}}^{\mathcal{B}} = [S]_{\mathcal{E}}^{\mathcal{C}} \cdot
  [T]_{\mathcal{C}}^{\mathcal{B}}$, and the change of basis is $[\mathrm{id}_V]_{\mathcal{B}}^{\mathcal{B}'}$.
  `tools/check-repmatrix.pl` checks the products.
- `:=` for every definition and assignment, `=` for statements. `T \colon V \to W`. `\subseteq` for subsets.
- Row operations stand over the arrow, `\xrightarrow{R_j + c \cdot R_i \to R_j}` (the row that changes comes
  first and again after the arrow), `c \cdot R_i \to R_i` with $c \ne 0$, `R_i \leftrightarrow R_j`. One
  arrow, one operation. Rows are $R_i$; $E_{ij}$ is the matrix with a single $1$.
- Parts of a statement are **(a)**, **(b)**: `enumerate` with plain `\item`, cited as
  `\cref{...} \textbf{(b)}`.
- The macros of the preamble, never `\operatorname{...}`: `\M \GL \ColS \RowS \Fib \Sp \Img \Ima \Rea \Eig
  \gEig \End \Hom \id \Tr \rank \rankcol \rankrow \sgn \Sol \Spec \diag \blockdiag \adj \dist \Orth \Unit
  \SOrth \SUnit \Mult \Sym \Alt \perm \Vol \transp \pivot`. `\Img` is the image of a map, `\Ima` the imaginary part.

## 5. Formulas

- A display is part of its sentence: it has its punctuation, and the sentence that leads into it has a verb
  (*Adding both equations gives*, not *Adding both equations:*).
- **Brackets are as tall as their content.** In displays, `\left( ... \right)` around sums, fractions, roots
  and matrices, and `\left\{ ... \;\middle|\; ... \right\}` for sets with such content. In running text,
  `\left( ... \right)` around a small fraction and `\bigl( ... \bigr)` around brackets within brackets. The
  preamble (`mleftright`, `\delimiterfactor`) sets the spacing and how much the brackets grow, as in the
  Algebra book.
- Small fractions stay `\frac` in running text. A matrix in running text is a `smallmatrix` in
  `\left( ... \right)` and has at most two rows; larger ones are displayed.
- Long computations go into `align*`, one step per line, with the reason in words. Nothing runs into the
  margin.
- Diagrams with `tikz-cd`. Words such as `finite-di\-men\-sional` carry hyphenation hints, because TeX does
  not hyphenate a word that contains a hyphen.

## 6. Exercises and solutions

- An exercise stands where its material is. It ends with up to three notes, in this order: `\exhint{...}`,
  `\exinfo{\sheet{27}, Problem 4.}` (its source, if it comes from a problem sheet), `\exsol{sol:...}`. The macro
  `\sheet{27}` prints the course, the semester, the sheet and its date (*Linear Algebra II, Spring 2026, Problem Sheet
  27 (May 22)*); a second sheet in the same note is `\sheetnumber{28}`. The table of the dates is in the preamble. An exercise without a source
  line comes from the lectures. The optional argument of `\exhint` records who wrote the hint and is not
  printed.
- Every exercise has a worked solution under the last heading of the chapter or section,
  `\subsection{Solutions to the Exercises}`. It begins with `\label{sol:...}` and names its exercise in the
  title: `[Solution to \cref{exc:...}]`.
- `exercisesolution` closes with *Q.E.D.* (prove, show, check, decide with a reason), `exercisesolution*`
  with *Solved* (compute, find, describe, choose). An exercise that asks for both takes the first one.
- A solution is written for a student who is stuck: say what the idea is, then carry it out. Two different
  approaches may both stay if each teaches something.

## 7. Headings, index and glossary

- `\section` for the lettered sections, `\subsection` (unnumbered) for a group of statements that belong
  together. Title case (*A Digression on Polynomials*), "and" instead of "&", no German, no question marks.
- `\newterm{term}` prints a new term and files it in the index; `\newterm[basis]{bases}` files it under
  another entry; `\defterm{...}` files a term that no single phrase names. Entries that start with a formula
  need a sort key (`T-cyclic subspace@$T$-cyclic subspace`). Every definition puts a term into the index
  (`tools/check-index.pl`). A term that ends in *matrix*, *map*, *group* or a similar noun is also filed under the
  noun, without further work.
- A plain `\index{...}` marks a place where a topic comes back (normal type; definitions are bold). The references
  from one name to another (*JNF, see Jordan normal form*) are in `content/backmatter.tex`.
- A new term with a German name also goes into the list in `tools/glossary.py`; `py -I tools/glossary.py` writes
  `content/glossary.tex`. Unexpected pairs are explained in front of the glossary (`content/backmatter.tex`).

## 8. Before a commit

1. `latexmk` builds the book without errors, undefined references or lines that run into the margin.
2. `bash tools/check.sh` passes (references, products of representation matrices, index).
3. The changed pages were looked at, every new figure in particular.
4. The rebuilt `en-linalg-2.pdf` is part of the same commit as the change (see `CLAUDE.md`).
