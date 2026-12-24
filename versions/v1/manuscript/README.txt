The exact maximum in Kawabe's zero-cyclic equalization problem
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build the paper with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is inline.

Run the finite checks with Python 3.9 or later and its standard library
    python3 check.py

The program enumerates all ordered pairs of binary words of equal weight
at lengths 1 through 8. It finds each pair's zero-only and one-only minima
by trying increasing insertion counts. For lengths 1 through 6 it also
finds each unrestricted minimum. Every list of common inserted blocks
corresponds to a nondecreasing list of original positions and a sequence
of bits in insertion order. An initial block can move to the end by a
common rotation. At equal length, a word occurs in the double of another
word exactly when the two are rotations.

The search stops with an error if any pair remains unsolved at the stated
bound. The zero-only maxima are 0, 0, 0, 1, 2, 4, 6, 9. Assertions also
test the two height cases, the height-range estimate, both corollaries
and the half-turn construction. The general proofs are in Sections 2
and 3. Section 4 links the Lean statements for the two branch bounds and
the exact zero-only maximum.
