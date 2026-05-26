---
title: "lziprecover(1): manual page for Lziprecover 1.7 - Linux man page"
source: "https://linux.die.net/man/1/lziprecover"
---

# lziprecover(1) - Linux man page

## Name

Lziprecover - manual page for Lziprecover 1.7

## Synopsis

**lziprecover** [ *options* ] *file*

## Description

Lziprecover - Member recoverer program for lzip compressed files.

Searches for members in .lz files, and writes each member in its own .lz file. You can then use 'lzip **-t** ' to test the integrity of the resulting files, and decompress those which are undamaged.

## Options

**-h** , **--help**
: display this help and exit

**-V** , **--version**
: output version information and exit

**-q** , **--quiet**
: suppress all messages

**-v** , **--verbose**
: be verbose (a 2nd **-v** gives more)

## Reporting Bugs

Report bugs to [lzip-bug@nongnu.org](mailto:lzip-bug@nongnu.org) Lzip home page: [http://www.nongnu.org/lzip/lzip.html](http://www.nongnu.org/lzip/lzip.html)

## Copyright

Copyright © 2009 Antonio Diaz Diaz. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.