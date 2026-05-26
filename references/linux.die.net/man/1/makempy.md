---
title: makempy(1) - Linux man page
source: "https://linux.die.net/man/1/makempy"
---

# makempy(1) - Linux man page

## Name

makempy - convert PDF or PostScript text to MetaPost graphics

## Synopsis

**makempy**

*filenam*

## Description

**makempy** takes MetaPost output files ( **.mpo* ) and translates them to **.mpy* files. In order to include text as a graphic into a file typeset with (Con) **TeX** (t), you extract the text from Postscript of PDF files using ***[pdftops](https://linux.die.net/man/1/pdftops)** (1)* and ***[pstoedit](https://linux.die.net/man/1/pstoedit)** (1)* , creating a Metapost input file.

This file can then be processed by **makempy** . The **makempy** script does its work without user intervention. When it deduces that there are no changes, it does not do anything; otherwise it reports its steps and any errors.

## Options

**--help**
: print basic usage information

**--silent**
: don't report status messages

**--force**
: always process the file (no checksum test)

**--noclean**
: don't remove temporary files when finished

**--pdftops**
: use ***[pdftops](https://linux.die.net/man/1/pdftops)** (1)* , part of the ***[xpdf](https://linux.die.net/man/1/xpdf)** (1)* programs, to convert PDF to PostScript

**--ghostscript**
: 
  use GhostScript (see ***[pdf2ps](https://linux.die.net/man/1/pdf2ps)** (1)* ) to convert PDF to
  
  PostScript

## Variables

When set, the environment variables GS and GS_PROG will be used to identify GHOSTSCRIPT. The names of the other programs that are used can be set with PDFTOPS and PSTOEDIT.

## See Also

***[mpost](https://linux.die.net/man/1/mpost)** (1)* , ***[mptopdf](https://linux.die.net/man/1/mptopdf)** (1)* , ***[pstoedit](https://linux.die.net/man/1/pstoedit)** (1)* , ***[texexec](https://linux.die.net/man/1/texexec)** (1)* .

The makempy manual, *mmakempy.pdf* ,

available from
: PRAGMA ADE laURL: [http://www.pragma-ade.com/dir/general/manuals/](http://www.pragma-ade.com/dir/general/manuals/) ra.

ConTeXt wiki laURL: [http://www.contextgarden.net](http://www.contextgarden.net/) ra.

## Author

This manual page was written by Frank K[:u]ster <[frank@kuesterei.ch](mailto:frank@kuesterei.ch)>, for the Debian GNU/Linux system. It may be used and modified by others without contacting the author.

## Referenced By

**[texmfstart](https://linux.die.net/man/1/texmfstart)** (1)