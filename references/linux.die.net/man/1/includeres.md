---
title: includeres(1) - Linux man page
source: "https://linux.die.net/man/1/includeres"
---

# includeres(1) - Linux man page

## Name

includeres - filter to include resources in a PostScript document

## Synopsis

**includeres** < *document.ps* > *output.ps*

## Description

*Includeres* includes resources (fonts, procsets, patterns, files, etc) in place of *%%IncludeResource* comments in a PostScript document. The resources are searched for in the current directory and the system default directory under the resource name, and with an appropriate extension. The pipeline extractres file.ps | includeres >out.ps

will move all resources appearing in a document to the document prologue, removing redundant copies. The output file can then be put through page re-arrangement filters such as *psnup* or *pstops* safely.

## Files

/usr/share/psutils - system resource directory.

## Author

Copyright © Angus J. C. Duggan 1991-1995

## See Also

***[psbook](https://linux.die.net/man/1/psbook)** (1)* , ***[psselect](https://linux.die.net/man/1/psselect)** (1)* , ***[pstops](https://linux.die.net/man/1/pstops)** (1)* , ***[epsffit](https://linux.die.net/man/1/epsffit)** (1)* , ***[psnup](https://linux.die.net/man/1/psnup)** (1)* , ***[psresize](https://linux.die.net/man/1/psresize)** (1)* , ***[psmerge](https://linux.die.net/man/1/psmerge)** (1)* , ***[fixscribeps](https://linux.die.net/man/1/fixscribeps)** (1)* , ***[getafm](https://linux.die.net/man/1/getafm)** (1)* , ***[fixdlsrps](https://linux.die.net/man/1/fixdlsrps)** (1)* , ***[fixfmps](https://linux.die.net/man/1/fixfmps)** (1)* , ***[fixpsditps](https://linux.die.net/man/1/fixpsditps)** (1)* , ***[fixpspps](https://linux.die.net/man/1/fixpspps)** (1)* , ***[fixtpps](https://linux.die.net/man/1/fixtpps)** (1)* , ***[fixwfwps](https://linux.die.net/man/1/fixwfwps)** (1)* , ***[fixwpps](https://linux.die.net/man/1/fixwpps)** (1)* , ***[fixwwps](https://linux.die.net/man/1/fixwwps)** (1)* , ***[extractres](https://linux.die.net/man/1/extractres)** (1)* , ***includeres** (1)*

## Trademarks

**PostScript** is a trademark of Adobe Systems Incorporated.

## Bugs

*includeres* does not alter the *%%DocumentNeededResources* comments.

## Referenced By

**[fixmacps](https://linux.die.net/man/1/fixmacps)** (1)