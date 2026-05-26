---
title: dvihp(1) - Linux man page
source: "https://linux.die.net/man/1/dvihp"
---

# dvihp(1) - Linux man page

## Name

dvihp - convert a TeX DVI file to Hewlett-Packard PCL

## Synopsis

**dvihp** [ *options* ] *dvifile* [.dvi]

## Description

**dvihp** translates the given *dvifile* to Hewlett-Packard PCL using ***[dvicopy](https://linux.die.net/man/1/dvicopy)** (1)* then $DVILJ (dvilj4 by default).

In the absence of other options, pipe the PCL to $SPOOL (lpr by default).

## Options

Options are recognized from dvips where possible:

**-A**
: print odd pages

**-B**
: print even pages

**-d** *n*
: set debug bits to *n* (see documentation)

**-D** *n*
: set resolution to *n*

**-f**
: run as filter

**-l** *n*
: don't print pages after *n*

**-m**
: manual feed

**-n** *n*
: print *n* pages

**-O** *a* , *b*
: set/change paper offset to *a* , *b* mm.

**-o** *s*
: output to *s* instead of spooling

**-p** *n*
: don't print pages before *n* .

**-Ps**
: pass directly to lpr.

**-v**
: verbose operation.

**-x** *n*
: set magnification to *n* .

**--help**
: write usage summary.

Other options are passed to the dvilj program.

## Bugs

Email bug reports to [tex-k@mail.tug.org](mailto:tex-k@mail.tug.org).

## See Also

***[dvicopy](https://linux.die.net/man/1/dvicopy)** (1)* , ***[dvilj4](https://linux.die.net/man/1/dvilj4)** (1)* .