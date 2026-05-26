---
title: "mkindex(1): process LaTeX index/glossary files - Linux man page"
source: "https://linux.die.net/man/1/mkindex"
---

# mkindex(1) - Linux man page

## Name

mkindex - script to process LaTeX index and glossary files

## Synopsis

**mkindex** *BASENAME* [.idx] ...

## Description

**mkindex** runs ***[makeindex](https://linux.die.net/man/1/makeindex)** (1)* on any index (CW.idx) or glossary (CW.glo) files created by TeXing the file *BASENAME* .tex.

## Files

*gind.ist*
: MakeIndex index style file

*gglo.ist*
: MakeIndex glossary style file

## See Also

***[makeindex](https://linux.die.net/man/1/makeindex)** (1)*

## Bugs

None known, but report any bugs found to <[tex-live@tug.org](mailto:tex-live@tug.org)> (mailing list).

## Author

Written by Thomas Esser <[te@informatik.uni-hannover.de](mailto:te@informatik.uni-hannover.de)>.

This manual page was written by C.M.

Connelly
: <[c@eskimo.com](mailto:c@eskimo.com)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).