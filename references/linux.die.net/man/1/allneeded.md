---
title: allneeded(1) - Linux man page
source: "https://linux.die.net/man/1/allneeded"
---

# allneeded(1) - Linux man page

## Name

allneeded - force the calculation of all fonts now needed

## Synopsis

**allneeded [-r] files ...**

## Description

*allneeded* forces the calculation of all fonts that are needed to preview a set of dvi files. Just specify where the program should search for files on the commandline. The fonts generation is triggered by running ***[dvips](https://linux.die.net/man/1/dvips)** (1)* over all accessible dvi-files. Therefore, the fonts are created in the resolution needed by dvips.

If the -r flag is specified, the command ***[dvired](https://linux.die.net/man/1/dvired)** (1)* will be used instead of dvips.

*allneeded* does not recalculate existing fonts (as long as the Metafont mode does not change).

## See Also

***[allec](https://linux.die.net/man/1/allec)** (1)* , ***[allcm](https://linux.die.net/man/1/allcm)** (1)* , ***[dvips](https://linux.die.net/man/1/dvips)** (1)* , ***[dvired](https://linux.die.net/man/1/dvired)** (1)* .

## Author

Thomas Esser <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)>

## Referenced By

**[fontimport](https://linux.die.net/man/1/fontimport)** (1)