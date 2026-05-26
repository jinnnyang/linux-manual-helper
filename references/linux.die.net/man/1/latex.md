---
title: latex(1) - Linux man page
source: "https://linux.die.net/man/1/latex"
---

# latex(1) - Linux man page

## Name

latex, elatex, lambda, pdflatex - structured text formatting and typesetting

## Synopsis

**latex** [ first line ]

## Description

This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual *Web2C: A TeX implementation* .

The LaTeX language is described in the book *LaTeX - A Document Preparation System* . LaTeX is a TeX macro package, not a modification to the TeX source program, so all the capabilities described in **[tex](https://linux.die.net/man/1/tex)** (1) are present.

The LaTeX macros encourage writers to think about the content of their documents, rather than the form. The ideal, very difficult to realize, is to have no formatting commands (like ''switch to italic'' or ''skip 2 picas'') in the document at all; instead, everything is done by specific markup instructions: ''emphasize'', ''start a section''.

The primary source of documentation for LaTeX is the LaTeX manual referenced below, and the local guide in the file *local-guide.tex* or *local.tex* or some such.

**elatex** is the e-TeX extended mode version of LaTeX format.

**lambda** is the Omega version of the LaTeX format.

**pdflatex** is the pdfTeX version of the LaTeX format.

On some systems **latex209** and **slitex** are available for compatibility with older versions of LaTeX. These should not be used for new texts.

## See Also

**amslatex** (1), **[amstex](https://linux.die.net/man/1/amstex)** (1), **[pdflatex](https://linux.die.net/man/1/pdflatex)** (1), **[pdftex](https://linux.die.net/man/1/pdftex)** (1), **[tex](https://linux.die.net/man/1/tex)** (1).

Leslie Lamport, *LaTeX - A Document Preparation System* , Addison-Wesley, 1985, ISBN 020115790X.

Frank Mittelbach, Michel Goossens, Johannes Braams, David Carlisle, and Chris Rowley, *LaTeX Companion* , Addison-Wesley, 2004, ISBN 0201362996 (2nd edition).

*LaTeX Graphics Companion* , available as part of a boxed set: *The LaTeX Companions, Revised Boxed Set : A Complete Guide and Reference for Preparing, Illustrating, and Publishing Technical Documents* (2nd Edition), by Frank Mittelbach, Michel Goossens, Sebastian Rahtz, Helmut Kopka, Patrick W. Daly (Addison-Wesley, 2004, ISBN 0321269446).

## Referenced By

**[bibtex](https://linux.die.net/man/1/bibtex)** (1), **[catdoc](https://linux.die.net/man/1/catdoc)** (1), **[dvibook](https://linux.die.net/man/1/dvibook)** (1), **[dviconcat](https://linux.die.net/man/1/dviconcat)** (1), **[dvips](https://linux.die.net/man/1/dvips)** (1), **[dviselect](https://linux.die.net/man/1/dviselect)** (1), **[dvitodvi](https://linux.die.net/man/1/dvitodvi)** (1), **[fig2ps](https://linux.die.net/man/1/fig2ps)** (1), **[fig2ps2tex](https://linux.die.net/man/1/fig2ps2tex)** (1), **[fpdoc](https://linux.die.net/man/1/fpdoc)** (1), **[lacheck](https://linux.die.net/man/1/lacheck)** (1), **[latex2html](https://linux.die.net/man/1/latex2html)** (1), **[latex2rtf](https://linux.die.net/man/1/latex2rtf)** (1), **[linuxdoc](https://linux.die.net/man/1/linuxdoc)** (1), **[lyx](https://linux.die.net/man/1/lyx)** (1), **[makeskel](https://linux.die.net/man/1/makeskel)** (1), **[mptopdf](https://linux.die.net/man/1/mptopdf)** (1), **[pdfjadetex](https://linux.die.net/man/1/pdfjadetex)** (1), **[ps2frag](https://linux.die.net/man/1/ps2frag)** (1), **[pslatex](https://linux.die.net/man/1/pslatex)** (1), **[sgml2latex](https://linux.die.net/man/1/sgml2latex)** (1), **[tex2lyx](https://linux.die.net/man/1/tex2lyx)** (1), **[tex4ht](https://linux.die.net/man/1/tex4ht)** (1), **[xmltex](https://linux.die.net/man/1/xmltex)** (1)