---
title: rubibtex(1) - Linux man page
source: "https://linux.die.net/man/1/rubibtex"
---

# rubibtex(1) - Linux man page

## Name

rubibtex - make a bibliography for (La)TeX using Russian letters as item names

## Synopsis

**rubibtex** *BASENAME*

## Description

**rubibtex** is used to run ***[bibtex](https://linux.die.net/man/1/bibtex)** (1)* on auxiliary files with Russian characters in item names (citation keys). It is part of the T2 package.

**rubibtex** copies the auxiliary file to */tmp* , uses ***[sed](https://linux.die.net/man/1/sed)** (1)* to convert Cyrillic character commands to their 8-bit ASCII equivalents; runs ***[bibtex](https://linux.die.net/man/1/bibtex)** (1)* on the modified file; and finally moves the original auxiliary file back (overwriting the modified file).

**rubibtex** assumes that the ***[bibtex](https://linux.die.net/man/1/bibtex)** (1)* database (CWbib) files are encoded with the KOI8-R encoding.

## Files

*basename.aux*
: LaTeX auxiliary file

## Bugs

None known, but report any bugs found to the authors.

## Copyright

The T2 package is Copyright 1997-1999 Werner Lemberg,

Vladimir
: Volovich and any individual authors listed elsewhere in package files.

It may be distributed under the conditions of the LaTeX Project Public License, either version 1.1 of this license or (at your option) any later version.

## See Also

***[bibtex](https://linux.die.net/man/1/bibtex)** (1)* , ***[sed](https://linux.die.net/man/1/sed)** (1)* , <[ftp://ftp.vsu.ru/pub/tex/T2/README](ftp://ftp.vsu.ru/pub/tex/T2/README)>.

## Author

Werner Lemberg <[wl@gnu.org](mailto:wl@gnu.org)>, Vladimir Volovich <[TeX@vvv.vsu.ru](mailto:TeX@vvv.vsu.ru)>.

This manual page was written by C.M. Connelly <[c@eskimo.com](mailto:c@eskimo.com)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).