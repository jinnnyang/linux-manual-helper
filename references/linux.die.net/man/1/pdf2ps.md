---
title: pdf2ps(1) - Linux man page
source: "https://linux.die.net/man/1/pdf2ps"
---

# pdf2ps(1) - Linux man page

## Name

pdf2ps - Ghostscript PDF to PostScript translator

## Synopsis

**pdf2ps** [ *options* ] *input.pdf [output.ps]*

## Description

**pdf2ps** uses ***[gs](https://linux.die.net/man/1/gs)** (1)* to convert the Adobe **Portable Document Format** (PDF) file "input.pdf" to **PostScript** (tm) in "output.ps". Normally the output is allowed to use PostScript Level 2 (but not PostScript LanguageLevel 3) constructs; the **-dLanguageLevel=1** option restricts the output to Level 1, while **-dLanguageLevel=3** allows using LanguageLevel 3 in the output.

## Files

Run " **gs -h** " to find the location of Ghostscript documentation on your system, from which you can get more details.

## Version

This document was last revised for Ghostscript version 8.70.

## Author

Artifex Software, Inc. are the primary maintainers of Ghostscript.

## Referenced By

**[makempy](https://linux.die.net/man/1/makempy)** (1)