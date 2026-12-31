"""Writes content/glossary.tex, the English-German glossary, from the list below.

    py -I tools/glossary.py

Both directions come from the same list, so a pair is added or corrected here and never in the generated file.
A pair is "English | German". A German side with several words, separated by commas, is listed under each of them in
the German-English part; words in parentheses belong to the entry but are not used for sorting. Spelling as in
Switzerland, with ss. The German words are those of the German problem sheets of the course where they have one. The
notes in front of the lists (false friends, letters) are in content/backmatter.tex. The tool and the layout are those
of the Algebra I book.
"""
import pathlib
import re
import unicodedata

PAIRS = """
abelian group | abelsche Gruppe
additive inverse | additives Inverses
additive map | additive Abbildung
adjoint map | adjungierte Abbildung, Adjungierte
adjoint matrix | adjungierte Matrix
adjugate matrix | Adjunkte, komplementäre Matrix
affine line | affine Gerade
affine map | affine Abbildung
affine plane | affine Ebene
affine space | affiner Raum
algebraic multiplicity | algebraische Vielfachheit, arithmetische Vielfachheit
alternating | alternierend
alternating group | alternierende Gruppe
angle | Winkel
annihilator | Annullator
antilinear map | antilineare Abbildung, semilineare Abbildung
antisymmetric | antisymmetrisch, schiefsymmetrisch
assumption | Annahme, Voraussetzung
augmented matrix | erweiterte Matrix
automorphism | Automorphismus
axis of rotation | Drehachse, Rotationsachse
basis | Basis
basis extension property | Basisergänzungssatz
bidual space | Bidualraum
bijective | bijektiv
bilinear form | Bilinearform
bilinear map | bilineare Abbildung
binomial coefficient | Binomialkoeffizient
block diagonal matrix | Blockdiagonalmatrix
canonical | kanonisch
cardinality | Mächtigkeit, Kardinalität
Cartesian product | kartesisches Produkt
Cauchy-Schwarz inequality | Cauchy-Schwarz-Ungleichung
Cayley-Hamilton theorem | Satz von Cayley-Hamilton
change of basis | Basiswechsel
change of basis matrix | Basiswechselmatrix, Übergangsmatrix
characteristic of a field | Charakteristik eines Körpers
characteristic polynomial | charakteristisches Polynom
codomain | Zielbereich, Zielmenge
coefficient | Koeffizient
coefficient matrix | Koeffizientenmatrix
cofactor | Kofaktor
column | Spalte
column rank | Spaltenrang
column space | Spaltenraum
column vector | Spaltenvektor
commutative diagram | kommutatives Diagramm
commutative ring | kommutativer Ring
companion matrix | Begleitmatrix
complement of a set | Komplement einer Menge
complement of a subspace | Komplement eines Unterraums
complex conjugation | komplexe Konjugation
complex number | komplexe Zahl
composition | Komposition, Verkettung
congruent matrices | kongruente Matrizen
conjunction | Konjunktion
constant map | konstante Abbildung
constant term | konstanter Term, Absolutglied
contradiction | Widerspruch
contrapositive | Kontraposition
convergence | Konvergenz
converse | Umkehrung
coordinate | Koordinate
coordinate vector | Koordinatenvektor
coset | Nebenklasse, Restklasse
countable | abzählbar
Cramer's rule | cramersche Regel
cross product | Kreuzprodukt, Vektorprodukt
cycle | Zykel, Zyklus
cyclic subspace | zyklischer Unterraum
De Morgan's laws | de-morgansche Gesetze
decomposition | Zerlegung
degenerate | ausgeartet, entartet
degree of a polynomial | Grad eines Polynoms
derivative | Ableitung
determinant | Determinante
determinant function | Determinantenfunktion
diagonal entry | Diagonaleintrag
diagonal matrix | Diagonalmatrix
diagonalizable | diagonalisierbar
dimension | Dimension
direct sum | direkte Summe
direction space | Richtungsraum
disjoint | disjunkt
disjunction | Disjunktion
distance | Abstand
division with remainder | Division mit Rest
divisor | Teiler
domain | Definitionsbereich
dual basis | duale Basis
dual map | duale Abbildung
dual space | Dualraum
eigenspace | Eigenraum
eigenvalue | Eigenwert
eigenvector | Eigenvektor
element | Element
elementary matrix | Elementarmatrix
elementary row operation | elementare Zeilenumformung, Zeilenoperation
embedding | Einbettung
empty set | leere Menge
endomorphism | Endomorphismus
entry of a matrix | Eintrag einer Matrix
epimorphism | Epimorphismus
equation | Gleichung
equivalence | Äquivalenz
equivalence class | Äquivalenzklasse
equivalence relation | Äquivalenzrelation
equivalent matrices | äquivalente Matrizen
Euclidean space | euklidischer Raum
even permutation | gerade Permutation
existential quantifier | Existenzquantor
extension of a map | Fortsetzung einer Abbildung
exterior power | äussere Potenz
exterior product, wedge product | äusseres Produkt, Dachprodukt
family of vectors | Familie von Vektoren
Fibonacci sequence | Fibonacci-Folge
field | Körper
finite-dimensional | endlichdimensional
finite field | endlicher Körper
First Isomorphism Theorem | Homomorphiesatz
fixed point | Fixpunkt
football theorem | Satz vom Fussball
formal linear combination | formale Linearkombination
free variable | freie Variable
Frobenius norm | Frobeniusnorm
function | Funktion
Fundamental Theorem of Algebra | Fundamentalsatz der Algebra
Gaussian elimination | Gauss-Verfahren, Gauss-Elimination
general linear group | allgemeine lineare Gruppe
generalized eigenspace | Hauptraum, verallgemeinerter Eigenraum
generating set | Erzeugendensystem
geometric multiplicity | geometrische Vielfachheit
golden ratio | goldener Schnitt
Gram matrix | gramsche Matrix, Gram-Matrix
Gram-Schmidt process | Gram-Schmidt-Verfahren
graph of a map | Graph einer Abbildung
group | Gruppe
Hermitian matrix | hermitesche Matrix
Hermitian product | hermitesches Skalarprodukt
Hermitian space, unitary space | unitärer Raum
homogeneous system | homogenes Gleichungssystem
homomorphism | Homomorphismus
idempotent | idempotent
identity map | Identität, identische Abbildung
identity matrix | Einheitsmatrix
image | Bild
implication | Implikation
index set | Indexmenge
induction | vollständige Induktion
inequality | Ungleichung
infinite-dimensional | unendlichdimensional
inhomogeneous system | inhomogenes Gleichungssystem
injective | injektiv
inner product | Skalarprodukt, inneres Produkt
inner product space | Skalarproduktraum
integer | ganze Zahl
intersection | Durchschnitt, Schnitt
invariant subspace | invarianter Unterraum
inverse map | Umkehrabbildung
inverse matrix | inverse Matrix, Inverse
invertible matrix | invertierbare Matrix, reguläre Matrix
isometry | Isometrie
isomorphic | isomorph
isomorphism | Isomorphismus
Jordan basis | Jordanbasis
Jordan block | Jordanblock
Jordan chain | Jordankette
Jordan normal form | jordansche Normalform
kernel | Kern
Kronecker delta | Kronecker-Delta
Kronecker product | Kronecker-Produkt
Laplace expansion | laplacescher Entwicklungssatz
leading coefficient | Leitkoeffizient
leading principal minor | führender Hauptminor
Leibniz formula | Leibniz-Formel
lemma | Lemma, Hilfssatz
length of a vector | Länge eines Vektors
light cone | Lichtkegel
linear combination | Linearkombination
linear dependence | lineare Abhängigkeit
linear equation | lineare Gleichung
linear factor | Linearfaktor
linear functional | Linearform, lineares Funktional
linear independence | lineare Unabhängigkeit
linear map | lineare Abbildung
linear subspace | Untervektorraum, Unterraum, Teilraum
linearly dependent | linear abhängig
linearly independent | linear unabhängig
Lorentz transformation | Lorentz-Transformation
lower triangular matrix | untere Dreiecksmatrix
map | Abbildung
matrix | Matrix
matrix multiplication | Matrixmultiplikation
minimal polynomial | Minimalpolynom
minor | Minor
Möbius strip | Möbiusband
monic polynomial | normiertes Polynom
monomorphism | Monomorphismus
multilinear map | multilineare Abbildung
multiple | Vielfaches
multiple zero | mehrfache Nullstelle
multiplicative inverse | multiplikatives Inverses
multiplicity of a zero | Vielfachheit einer Nullstelle
natural number | natürliche Zahl
negation | Negation, Verneinung
neutral element | neutrales Element
nilpotency index | Nilpotenzindex
nilpotent | nilpotent
non-degenerate | nicht ausgeartet
norm | Norm
normal endomorphism | normaler Endomorphismus
normal form | Normalform
nullity | Defekt
odd permutation | ungerade Permutation
ordered pair | geordnetes Paar
orthogonal | orthogonal, senkrecht
orthogonal basis | Orthogonalbasis
orthogonal complement | orthogonales Komplement
orthogonal group | orthogonale Gruppe
orthogonal matrix | orthogonale Matrix
orthogonal projection | Orthogonalprojektion
orthonormal basis | Orthonormalbasis
orthonormal system | Orthonormalsystem
parallelepiped | Parallelepiped, Spat
parallelogram identity | Parallelogrammidentität
particular solution | spezielle Lösung, partikuläre Lösung
partition of a set | Zerlegung einer Menge
permanent | Permanente
permutation | Permutation
permutation matrix | Permutationsmatrix
pivot | Pivotelement
plane | Ebene
polar decomposition | Polarzerlegung
polarization identity | Polarisationsformel
polynomial | Polynom
positive definite | positiv definit
power | Potenz
power set | Potenzmenge
predicate | Prädikat
preimage, inverse image | Urbild
principal axis | Hauptachse
principal axis theorem | Hauptachsentransformation
projection | Projektion
proof | Beweis
proof by contradiction | Widerspruchsbeweis
proper subset | echte Teilmenge
pure tensor | reiner Tensor
Pythagoras' theorem | Satz des Pythagoras
QR-decomposition | QR-Zerlegung
quadratic form | quadratische Form
quadric | Quadrik
quantifier | Quantor
quotient map | Quotientenabbildung
quotient space | Quotientenraum, Faktorraum
rank | Rang
rank-nullity theorem | Rangsatz, Dimensionsformel
ratio | Verhältnis
real number | reelle Zahl
reflection | Spiegelung
remainder | Rest
representation matrix | Darstellungsmatrix, Abbildungsmatrix
representative | Vertreter, Repräsentant
restriction of a map | Einschränkung einer Abbildung
Riesz' representation theorem | Darstellungssatz von Riesz
ring | Ring
rotation | Drehung, Rotation
row | Zeile
row rank | Zeilenrang
row-reduced echelon matrix | Matrix in reduzierter Zeilenstufenform
row space | Zeilenraum
row vector | Zeilenvektor
rule of Sarrus | Regel von Sarrus
scalar | Skalar
scalar multiplication | Skalarmultiplikation
scalar product | Skalarprodukt
self-adjoint | selbstadjungiert
sequence | Folge
set | Menge
set difference | Differenzmenge
set of solutions | Lösungsmenge
sign of a permutation | Signum einer Permutation, Vorzeichen einer Permutation
signature | Signatur
similar matrices | ähnliche Matrizen
simple zero | einfache Nullstelle
singular value | Singulärwert
singular value decomposition | Singulärwertzerlegung
skew field | Schiefkörper
skew-symmetric matrix | schiefsymmetrische Matrix
solution | Lösung
span | lineare Hülle, Erzeugnis, Spann
special orthogonal group | spezielle orthogonale Gruppe
special unitary group | spezielle unitäre Gruppe
spectral theorem | Spektralsatz
spectrum | Spektrum
splitting into linear factors | Zerfallen in Linearfaktoren
square matrix | quadratische Matrix
standard basis | Standardbasis, kanonische Basis
standard scalar product | Standardskalarprodukt
standard vector | Standardbasisvektor, Standardvektor
statement | Aussage
Steinitz exchange theorem | Austauschsatz von Steinitz
submatrix | Untermatrix, Teilmatrix
subset | Teilmenge
sum of subspaces | Summe von Unterräumen
surjective | surjektiv
Sylvester's criterion | Hauptminorenkriterium
Sylvester's law of inertia | Trägheitssatz von Sylvester
symmetric difference | symmetrische Differenz
symmetric group | symmetrische Gruppe
symmetric matrix | symmetrische Matrix
system of linear equations | lineares Gleichungssystem
tensor | Tensor
tensor product | Tensorprodukt
Thales' theorem | Strahlensatz
theorem | Satz, Theorem
trace | Spur
transposed matrix | transponierte Matrix, Transponierte
transposition | Transposition
triangle inequality | Dreiecksungleichung
trigonalizable | trigonalisierbar
trivial solution | triviale Lösung
union | Vereinigung
unique | eindeutig
unique existence | eindeutige Existenz
unit vector | Einheitsvektor
unitary group | unitäre Gruppe
unitary matrix | unitäre Matrix
unity | Einselement, Eins
universal property | universelle Eigenschaft
universal quantifier | Allquantor
upper triangular matrix | obere Dreiecksmatrix
Vandermonde matrix | Vandermonde-Matrix
variable | Variable, Unbekannte
vector | Vektor
vector space | Vektorraum
volume | Volumen
well-defined | wohldefiniert
Wilson's theorem | Satz von Wilson
zero map | Nullabbildung
zero matrix | Nullmatrix
zero of a polynomial, root | Nullstelle eines Polynoms
zero polynomial | Nullpolynom
zero vector | Nullvektor
"""


def key(word):
    """Sort key: without accents, parentheses and markup; ss for a sharp s."""
    w = re.sub(r"\([^)]*\)|\$[^$]*\$|--", " ", word)
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z]+", " ", w.lower()).strip()


def alternatives(side):
    """The words separated by commas; commas inside parentheses do not count."""
    return [x.strip() for x in re.split(r",(?![^(]*\))", side)]


def listing(rows, item):
    out, letter = ["\\begin{glossarylist}"], None
    for left, right in sorted(rows, key=lambda r: (key(r[0]), r[0])):
        if key(left)[0].upper() != letter:
            letter = key(left)[0].upper()
            out.append("\\indexletter{" + letter + "}")
        out.append("\\" + item + "{" + left + "}{" + right + "}")
    return out + ["\\end{glossarylist}"]


def main():
    pairs = [tuple(x.strip() for x in l.split("|")) for l in PAIRS.strip().split("\n")]
    assert all(len(p) == 2 and all(p) for p in pairs), "a line is not of the form English | German"
    assert len({p[0] for p in pairs}) == len(pairs), "an English term occurs twice"
    german = [(w, en) for en, de in pairs for w in alternatives(de)]
    text = ["% Generated by tools/glossary.py. Edit the list there, not this file.",
            "\\section*{English--German}", ""] + listing(pairs, "glossaryitem") + [
            "", "\\section*{German--English}", ""] + listing(german, "glossaryback") + [""]
    out = pathlib.Path(__file__).resolve().parent.parent / "content" / "glossary.tex"
    out.write_bytes("\n".join(text).encode("utf-8"))
    print(f"{out.name}: {len(pairs)} pairs, {len(german)} German entries")


if __name__ == "__main__":
    main()
