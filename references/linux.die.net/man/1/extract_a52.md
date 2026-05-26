---
title: extract_a52(1) - Linux man page
source: "https://linux.die.net/man/1/extract_a52"
---

# extract_a52(1) - Linux man page

## Name

extract_a52 - extract ATSC A/52 audio from a MPEG stream.

## Synopsis

**extract_a52** [ *-h* ] [ *-s [track]* ] [ *-t pid* ] [ *file* ]

## Description

'extract_a52' extracts ATSC A/52 audio from a MPEG stream. Input is from stdin if no file is given.

**-h**
: display help

**-s track**
: set track number (0-7 or 0x80-0x87)

**-t pid**
: use transport stream demultiplexer, pid 0x10-0x1ffe

## Authors

Michel Lespinasse <[walken@zoy.org](mailto:walken@zoy.org)>  
Aaron Holtzman <[aholtzma@ess.engr.uvic.ca](mailto:aholtzma@ess.engr.uvic.ca)>  
And many others on the net.

## Reporting Bugs

Report bugs to <[liba52-devel@lists.sourceforge.net](mailto:liba52-devel@lists.sourceforge.net)>.

## Copyright

Copyright © 2000-2002 Michel Lespinasse  
Copyright © 1999-2000 Aaron Holtzman  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

***[a52dec](https://linux.die.net/man/1/a52dec)** (1)*