---
title: "pnmcat(1): concatenate Netpbm images - Linux man page"
source: "https://linux.die.net/man/1/pnmcat"
---

# pnmcat(1) - Linux man page

## Name

pnmcat - concatenate Netpbm images

## Synopsis

**pnmcat**

{ **-leftright** | **-lr** | **-topbottom** | **-tb** }

[ **-white** | **-black** ]

[ **-jtop** | **-jbottom** | **-jcenter** ]

*pnmfile* ...

Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.

## Description

This program is part of **Netpbm** (1).

**pnmcat** reads one or more PNM images as input, concatenates them either left to right or top to bottom, and produces a single PNM image as output.

To assemble a regular grid of images, you can use **pamundice** .

To do the reverse, you might use **pamdice** to split an image up into smaller ones of equal size or **pamcut** to chop off part of an image or extract part of an image.

**pnmtile** concatenates a single input image to itself repeatedly.

## Options

If the PNM images are not all the same height (left-right) or width (top-bottom), the smaller ones have to be justified with the largest. By default, **pnmcat** centers them, but you can specify justification to one side or the other with one of the **-j** *xxx* options. So, **-topbottom -jleft** would stack the PNMs on top of each other, flush with the left edge.

The **-white** and **-black** options specify what color to use to fill in the extra space when doing this justification. If neither is specified, **pnmcat** chooses whichever seems to be right for the images.

## See Also

**[pamundice](https://linux.die.net/man/1/pamundice)** (1), **[pamdice](https://linux.die.net/man/1/pamdice)** (1), **[pnmtile](https://linux.die.net/man/1/pnmtile)** (1), **[pamcut](https://linux.die.net/man/1/pamcut)** (1), **pnm** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

## Referenced By

**[pamlookup](https://linux.die.net/man/1/pamlookup)** (1), **[pnmcolormap](https://linux.die.net/man/1/pnmcolormap)** (1), **[pnmhisteq](https://linux.die.net/man/1/pnmhisteq)** (1), **[pnmindex](https://linux.die.net/man/1/pnmindex)** (1), **[pnmmargin](https://linux.die.net/man/1/pnmmargin)** (1), **[pnmmontage](https://linux.die.net/man/1/pnmmontage)** (1), **[pnmstitch](https://linux.die.net/man/1/pnmstitch)** (1), **[ppmrough](https://linux.die.net/man/1/ppmrough)** (1), **[ppmshift](https://linux.die.net/man/1/ppmshift)** (1)