---
title: "mpeg2dec(1): decode MPEG/MPEG2 video streams - Linux man page"
source: "https://linux.die.net/man/1/mpeg2dec"
---

# mpeg2dec(1) - Linux man page

## Name

mpeg2dec - decode MPEG and MPEG2 video streams

## Synopsis

**mpeg2dec** [ *-h* ] [ *-s [track]* ] [ *-t pid* ] [ *-c* ] [ *-o mode* ] [ *file* ]

## Description

'mpeg2dec' displays MPEG1 and MPEG2 video stream. Input is from stdin if no file is given.

**-h**
: display help and available video modes

**-s**
: use program stream demultiplexer, track 0-0xf or 0xe0-0xef

**-t pid**
: use transport stream demultiplexer, pid 0x10-0x1ffe

**-c**
: use c implementation, disables all accelerations

**-o** *mode*
: use video output driver 'mode'.  
  A list of modes is available using the **-h** option.

## Authors

Michel Lespinasse <[walken@zoy.org](mailto:walken@zoy.org)>  
Aaron Holtzman <[aholtzma@ess.engr.uvic.ca](mailto:aholtzma@ess.engr.uvic.ca)>  
And many others on the net.

## Reporting Bugs

Report bugs to <[libmpeg2-devel@lists.sourceforge.net](mailto:libmpeg2-devel@lists.sourceforge.net)>.

## Copyright

Copyright © 2000-2003 Michel Lespinasse  
Copyright © 1999-2000 Aaron Holtzman  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

***[extract_mpeg2](https://linux.die.net/man/1/extract_mpeg2)** (1)*

## Referenced By

**[mpeg2enc](https://linux.die.net/man/1/mpeg2enc)** (1), **[yuvplay](https://linux.die.net/man/1/yuvplay)** (1)