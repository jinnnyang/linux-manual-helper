---
title: dvipdf(1) - Linux man page
source: "https://linux.die.net/man/1/dvipdf"
---

# dvipdf(1) - Linux man page

## Name

dvipdf - Convert TeX DVI file to PDF using ghostscript and dvips

## Synopsis

**dvipdf** [ *options* ] *input.dvi* [ *output.pdf* ] ...

## Description

This script invokes ***[dvips](https://linux.die.net/man/1/dvips)** (1)* with the **-q** option, and pipes its output into ***[gs](https://linux.die.net/man/1/gs)** (1)* with the following options: **-q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite**as well as **-sOutputFile** and any options from the command-line.

## See Also

***[gs](https://linux.die.net/man/1/gs)** (1)* , ***[dvips](https://linux.die.net/man/1/dvips)** (1)*

## Version

This document was last revised for Ghostscript version 8.70.

## Author

Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.