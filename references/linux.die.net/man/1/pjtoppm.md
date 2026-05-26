---
title: pjtoppm(1) - Linux man page
source: "https://linux.die.net/man/1/pjtoppm"
---

# pjtoppm(1) - Linux man page

## Name

pjtoppm - convert an HP PaintJet file to a PPM image

## Synopsis

**pjtoppm**

[ *paintjet* ]

## Description

This program is part of **Netpbm** (1).

**pjtoppm** reads an HP PaintJet file as input and converts it into a PPM image. This was a quick hack to save some trees, and it only handles a small subset of the paintjet commands. In particular, it will only handle enough commands to convert most raster image files.

## References

HP PaintJet XL Color Graphics Printer User's Guide

## See Also

**[ppmtopj](https://linux.die.net/man/1/ppmtopj)** (1)

## Author

Copyright © 1991 by Christos Zoulas.

## Referenced By

**[pbmtolj](https://linux.die.net/man/1/pbmtolj)** (1), **[thinkjettopbm](https://linux.die.net/man/1/thinkjettopbm)** (1)