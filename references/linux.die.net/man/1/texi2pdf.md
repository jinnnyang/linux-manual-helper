---
title: "texi2pdf(1): create PDF file from Texinfo file - Linux man page"
source: "https://linux.die.net/man/1/texi2pdf"
---

# texi2pdf(1) - Linux man page

## Name

texi2pdf - create a PDF file from a Texinfo file

## Synopsis

**texi2pdf** [ *OPTION* ... ] *FILE* ...

## Description

**texi2pdf** sets the **TEX** environment variable to ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* and runs ***[texi2dvi](https://linux.die.net/man/1/texi2dvi)** (1)* , passing all options to ***[texi2dvi](https://linux.die.net/man/1/texi2dvi)** (1)* .

## Options

See ***[texi2dvi](https://linux.die.net/man/1/texi2dvi)** (1)* for relevant options.

## Environment

**TEX**
: set to ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* by the script

## See Also

***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* , ***[texi2dvi](https://linux.die.net/man/1/texi2dvi)** (1)* , ***[texinfo](https://linux.die.net/man/5/texinfo)** (5)* .

## Bugs

Problems with this script should be reported to the author or to the
: teTeX list, <[tetex@dbs.uni-hannover.de](mailto:tetex@dbs.uni-hannover.de)> (mailing list).

Problems with ***[texi2dvi](https://linux.die.net/man/1/texi2dvi)** (1)* should be reported to Karl Berry, the texinfo maintainer, at <[bug-texinfo@gnu.org](mailto:bug-texinfo@gnu.org)> (mailing list)

## Author

Written by Thomas Esser <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)>.

This manual page was written by C.M. Connelly <[c@eskimo.com](mailto:c@eskimo.com)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).