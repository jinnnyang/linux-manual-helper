---
title: pbm2g3(1) - Linux man page
source: "https://linux.die.net/man/1/pbm2g3"
---

# pbm2g3(1) - Linux man page

## Name

pbm2g3 - convert portable bitmaps (PBM) into G3 fax files

## Synopsis

**pbm2g3** [ **-r** ] [ **-w** <page **width>** ] [ **-h** <blank **lines>** ] [ **-d** ] [ **-a** ] [ *pbmfile* ]

## Description

Reads a portable bitmap as input, converting it into a G3 fax file on stdout. That file is suitable for faxing it with **[sendfax](https://linux.die.net/man/8/sendfax)** (8) or queueing it for faxing with **[faxspool](https://linux.die.net/man/1/faxspool)** (1) (provided that it gets a ''.g3'' suffix).

**[faxspool](https://linux.die.net/man/1/faxspool)** (1) uses **pbm2g3** (1) internally to convert various bitmap formats into fax g3 format.

## Options

**-a**

byte-aligns the end-of-line codes, inserting padding bits as necessary.
**-w <page width>**
: 
  sets the width of the resulting G3 page. Default is 1728. If you want to be able to fax it with sendfax, don't use anything else. For other fax programs, 2048, 2432, 864 and 1216 may be useful. For other purposes, use what you like.
  
  If you set it to 0, the width of the pbm file will be used.

**-h <blank lines>**
: 
  specifies the number of blank lines *pbm2g3* should prepend to each page. Default is 0.
  
  To produce identical output as pbmplus' pbm2g3 program (with my patch!) does, use ''-h 4''.

**-r**

reverse the bit order in the bytes.

**-d**

will one day make pbm2g3 prepend a digifax header to the page.

## References

The standard for Group 3 fax is defined in CCITT Recommendation T.4.

## Bugs

The -d option isn't implemented yet.

If a raw pbm file is converted, and the width of the g3 file is smaller than the width of the pbm file, the former is rounded up to the next multiple of 8.

## See Also

**[g32pbm](https://linux.die.net/man/1/g32pbm)** (1), **[pbm](https://linux.die.net/man/5/pbm)** (5), **[sendfax](https://linux.die.net/man/8/sendfax)** (8)

## Author

*pbm2g3* is Copyright © 1993 by Gert Doering, <[gert@greenie.muc.de](mailto:gert@greenie.muc.de)>. It is similar to the *pbmtog3* program in Jef Poskanzers *pbmplus* package, but it's a complete re-write. No code is copied.

## Referenced By

**[coverpg](https://linux.die.net/man/1/coverpg)** (1), **[mgetty_fax](https://linux.die.net/man/1/mgetty_fax)** (1)