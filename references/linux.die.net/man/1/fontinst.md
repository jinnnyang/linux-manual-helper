---
title: "fontinst(1): utility to run TeX as fontinst - Linux man page"
source: "https://linux.die.net/man/1/fontinst"
---

# fontinst(1) - Linux man page

## Name

fontinst - utility to run TeX as fontinst

## Synopsis

**fontinst** *package*

## Description

**fontinst** runs ***[tex](https://linux.die.net/man/1/tex)** (1)* with the **--progname** flag set to pretend to be the program fontinst (affecting Karl Berry paths).

Typing

CWfontinst fontinst.sty

will start ***[tex](https://linux.die.net/man/1/tex)** (1)* and give the user an interactive prompt (CW*) where fontinst commands can be typed (such as CW\latinfamily{ptm}{}\bye).

## See Also

***[tex](https://linux.die.net/man/1/tex)** (1)*

The fontinst manual, *fontinst.tex* .

Web page: <[http://tug.org/applications/fontinst/](http://tug.org/applications/fontinst/)>

## Bugs

None known, but report any bugs found to [tex-fonts@tug.org](mailto:tex-fonts@tug.org) (mailing list).

## Author

Thomas Esser <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)>

This manual page was written by C.M. Connelly <[c@eskimo.com](mailto:c@eskimo.com)>, for the Debian GNU/Linux system. It may be used by other distributions without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).

## Referenced By

**[texfont](https://linux.die.net/man/1/texfont)** (1)