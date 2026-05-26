---
title: allec(1) - Linux man page
source: "https://linux.die.net/man/1/allec"
---

# allec(1) - Linux man page

## Name

allcm - force the most important Computer-Modern-fonts to be calculated

## Synopsis

**allcm [-r]**

## Description

*allcm* forces a large number of Computer Modern Fonts to be calculated as pixel files. This is done through running ***[dvips](https://linux.die.net/man/1/dvips)** (1)* over a certain test-file. Therefore, the fonts are created in the resolution needed by dvips.

If the -r flag is specified, the command ***[dvired](https://linux.die.net/man/1/dvired)** (1)* will be used instead of dvips.

*allcm* does not recalculate existing fonts (as long as the Metafont mode does not change).

## See Also

***allec** (1)* , ***[allneeded](https://linux.die.net/man/1/allneeded)** (1)* , ***[dvips](https://linux.die.net/man/1/dvips)** (1)* , ***[dvired](https://linux.die.net/man/1/dvired)** (1)* .

## Author

Thomas Esser <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)>

## Referenced By

**[fontimport](https://linux.die.net/man/1/fontimport)** (1)