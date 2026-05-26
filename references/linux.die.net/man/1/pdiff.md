---
title: pdiff(1) - Linux man page
source: "https://linux.die.net/man/1/pdiff"
---

# pdiff(1) - Linux man page

## Name

pdiff - produce a pretty comparison between files

## Synopsis

**pdiff** *FILE1 FILE2* [ *-- A2PS-OPTIONS* ...]

## Description

Pretty print the differences between FILE1 and FILE2.

## Options

**-h** , **--help**

: display this help and exit

**-v** , **--version**
: display version information and exit

**-q** , **--quiet**
: don't print informational messages

**-o** , **--output** = *FILE*
: save the output in FILE

Options for a2ps are given after '--', for instance
: $ pdiff COPYING COPYING.LIB -- -Pdisplay

News, updates and documentation: [http://www.inf.enst.fr/~demaille/a2ps/](http://www.inf.enst.fr/~demaille/a2ps/).

## Author

Written by Akim Demaille.

## Reporting Bugs

Report bugs to <[bug-a2ps@gnu.org](mailto:bug-a2ps@gnu.org)>.

## Copyright

Copyright © 1997-1999 Akim Demaille, Miguel Santana  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**[a2ps](https://linux.die.net/man/1/a2ps)** (1), **[card](https://linux.die.net/man/1/card)** (1), **[fixps](https://linux.die.net/man/1/fixps)** (1), **pdiff** (1), **[psset](https://linux.die.net/man/1/psset)** (1), **[texi2dvi4a2ps](https://linux.die.net/man/1/texi2dvi4a2ps)** (1).

The full documentation for **pdiff** is maintained as a Texinfo manual. If the **info** and **pdiff** programs are properly installed at your site, the command

: **info pdiff**

should give you access to the complete manual.

## Referenced By

**[psmandup](https://linux.die.net/man/1/psmandup)** (1)