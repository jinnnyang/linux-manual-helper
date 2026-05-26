---
title: mkfontdesc(8) - Linux man page
source: "https://linux.die.net/man/8/mkfontdesc"
---

# mkfontdesc(8) - Linux man page

## Name

mkfontdesc - utility to create PK font description files

## Synopsis

**mkfontdesc**

## Description

**mkfontdesc** creates font description files for PK (bitmap) fonts.

## Files

*$TEXMFMAIN* /fonts/fontdesc
: output file

*$TEXMFMAIN* /fonts/fontdesc.bak
: backup of output file

## See Also

***[kpsetool](https://linux.die.net/man/1/kpsetool)** (1)* .

Web page: <http://tug.cs.umb.edu/tetex/>

## Diagnostics

"Ooops! font-directory $pk does not exist.  
Need to change value for $TEXMFMAIN?"

## Bugs

Report bugs to <[tetex@dbs.uni-hannover.de](mailto:tetex@dbs.uni-hannover.de)> (mailing list).

## Author

**mkfontdesc** was written by Roland Meier, and modified by Thomas Esser <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)>.

This manual page was written by C.M. Connelly <[c@eskimo.com](mailto:c@eskimo.com)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).