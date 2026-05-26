---
title: extractres(1) - Linux man page
source: "https://linux.die.net/man/1/extractres"
---

# extractres(1) - Linux man page

## Name

extractres - filter to extract resources from a PostScript document

## Synopsis

**extractres** [ **-m** ] < *document.ps* > *output.ps*

## Description

*Extractres* extracts resources (fonts, procsets, patterns, files, etc) appearing in a PostScript document, and puts appropriate *%%IncludeResource* comments in the document prologue. The extracted resources are written to files with the same name as the resource, and an appropriate extension. The pipeline extractres file.ps | includeres >out.ps

will move all resources appearing in a document to the document prologue, removing redundant copies. The output file can then be put through page re-arrangement filters such as *psnup* or *pstops* safely.

The **-m** option combines the resources of the same name into one file; this must be used for some programs which download fonts a bit at a time.

## Author

Copyright © Angus J. C. Duggan 1991-1995

## See Also

***[psbook](https://linux.die.net/man/1/psbook)** (1)* , ***[psselect](https://linux.die.net/man/1/psselect)** (1)* , ***[pstops](https://linux.die.net/man/1/pstops)** (1)* , ***[epsffit](https://linux.die.net/man/1/epsffit)** (1)* , ***[psnup](https://linux.die.net/man/1/psnup)** (1)* , ***[psresize](https://linux.die.net/man/1/psresize)** (1)* , ***[psmerge](https://linux.die.net/man/1/psmerge)** (1)* , ***[fixscribeps](https://linux.die.net/man/1/fixscribeps)** (1)* , ***[getafm](https://linux.die.net/man/1/getafm)** (1)* , ***[fixdlsrps](https://linux.die.net/man/1/fixdlsrps)** (1)* , ***[fixfmps](https://linux.die.net/man/1/fixfmps)** (1)* , ***[fixpsditps](https://linux.die.net/man/1/fixpsditps)** (1)* , ***[fixpspps](https://linux.die.net/man/1/fixpspps)** (1)* , ***[fixtpps](https://linux.die.net/man/1/fixtpps)** (1)* , ***[fixwfwps](https://linux.die.net/man/1/fixwfwps)** (1)* , ***[fixwpps](https://linux.die.net/man/1/fixwpps)** (1)* , ***[fixwwps](https://linux.die.net/man/1/fixwwps)** (1)* , ***extractres** (1)* , ***[includeres](https://linux.die.net/man/1/includeres)** (1)*

## Trademarks

**PostScript** is a trademark of Adobe Systems Incorporated.

## Bugs

*extractres* does not alter the *%%DocumentSuppliedResources* comments.

## Referenced By

**[fixmacps](https://linux.die.net/man/1/fixmacps)** (1)