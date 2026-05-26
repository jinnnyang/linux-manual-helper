---
title: pnmtile(1) - Linux man page
source: "https://linux.die.net/man/1/pnmtile"
---

# pnmtile(1) - Linux man page

## Name

pnmtile - replicate an image to fill a specified region

## Synopsis

**pnmtile** *width height* [ *pnmfile* ]

## Description

This program is part of **Netpbm** (1).

**pnmtile** reads a PNM image as input. Replicates it to fill an area of the specified dimensions and produces an image in the same format as output.

You can do pretty much the reverse with **pamdice** .

You can explicitly concatenate an image to itself (or anything else) with **pnmcat** .

If you're trying to tile multiple images into a superimage, see **pamundice** or (for a thumbnail sheet) **pnmindex** .

## See Also

**[pamdice](https://linux.die.net/man/1/pamdice)** (1), **[pnmcat](https://linux.die.net/man/1/pnmcat)** (1), **[pamdice](https://linux.die.net/man/1/pamdice)** (1), **[pnmindex](https://linux.die.net/man/1/pnmindex)** (1), **[pampop9](https://linux.die.net/man/1/pampop9)** (1), **pnm** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

## Referenced By

**[pamundice](https://linux.die.net/man/1/pamundice)** (1), **[ppmpat](https://linux.die.net/man/1/ppmpat)** (1)