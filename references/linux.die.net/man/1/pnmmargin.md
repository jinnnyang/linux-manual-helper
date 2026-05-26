---
title: "pnmmargin(1): add borders to PNM image - Linux man page"
source: "https://linux.die.net/man/1/pnmmargin"
---

# pnmmargin(1) - Linux man page

## Name

pnmmargin - add borders to a PNM image

## Synopsis

**pnmmargin** [ **-white** | **-black** | **-color** *colorspec* ] *size* [ *pnmfile* ]

## Description

This program is part of **Netpbm** (1).

**pnmmargin** adds a border around a PNM image.

## Options

You can specify the border color with the **-white** , **-black** , and **-color** options. If no color is specified, the program makes a guess.

To remove a border of a specified size from an image, use **pamcut** . **pnmcrop** also removes borders, but determines by itself what is border and what is subject.

For lower level control, including to add different size borders to different sides of the image, look at **pnmcat** .

If all you're trying to do is get the image up to a certain required size, **pamcut** may be what you want.

**pnmpad** does essentially the same thing, but gives you more control over the individual margins and does only black and white margins.

## See Also

**[pamcut](https://linux.die.net/man/1/pamcut)** (1) **[pnmcrop](https://linux.die.net/man/1/pnmcrop)** (1) **[pnmcat](https://linux.die.net/man/1/pnmcat)** (1) **[pnmpad](https://linux.die.net/man/1/pnmpad)** (1) **pnm** (1)

## Author

Copyright © 1991 by Jef Poskanzer.

## Referenced By

**[ppmshadow](https://linux.die.net/man/1/ppmshadow)** (1)