---
title: "ps2ps(1): Ghostscript PostScript distiller - Linux man page"
source: "https://linux.die.net/man/1/ps2ps"
---

# ps2ps(1) - Linux man page

## Name

ps2ps, eps2eps - Ghostscript PostScript "distiller"

## Synopsis

**ps2ps** [ *options* ] *input.ps output.ps*  
**eps2eps** [ *options* ] *input.eps output.eps*

## Description

**ps2ps** uses ***[gs](https://linux.die.net/man/1/gs)** (1)* to convert **PostScript** (tm) file "input.ps" to simpler, normalized and (usually) faster PostScript in "output.ps". Normally the output is allowed to use PostScript Level 2 or Level 3 constructs, but the **-dLanguageLevel=1** option restricts the output to Level 1.

**eps2eps** performs the equivalent optimization for Encapsulated PostScript (EPS) files.

Both accept any general Ghostscript command line options, and respectively options specific to the pswrite and epswrite devices.

## Files

Run " **gs -h** " to find the location of Ghostscript documentation on your system, from which you can get more details.

## Bugs

The pswrite device used by both **ps2ps** and **eps2eps** produces much lower level output than is desirable. Use with caution.

## See Also

***[ps2pdf](https://linux.die.net/man/1/ps2pdf)** (1)* , ***[ps2ascii](https://linux.die.net/man/1/ps2ascii)** (1)* , ***[ps2epsi](https://linux.die.net/man/1/ps2epsi)** (1)*

## Version

This document was last revised for Ghostscript version 8.70.

## Author

Artifex Software, Inc. are the primary maintainers of Ghostscript.