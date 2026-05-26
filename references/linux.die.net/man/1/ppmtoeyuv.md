---
title: ppmtoeyuv(1) - Linux man page
source: "https://linux.die.net/man/1/ppmtoeyuv"
---

# ppmtoeyuv(1) - Linux man page

## Name

ppmtoeyuv - convert a PPM image into a Berkeley YUV file

## Synopsis

**ppmtoeyuv**

[ *ppmfile* ]

## Description

This program is part of **Netpbm** (1).

**ppmtoeyuv** reads a PPM image as input and produces a Berkeley Encoder YUV (not the same as Abekas YUV) file on the Standard Output file.

With no argument, **ppmtoeyuv** takes input from Standard Input. Otherwise, *ppmfile* is the file specification of the input file.

**ppmtoeyuv** handles multi-image PPM input streams, outputting consecutive eyuv images. There must be at least one image, though.

## See Also

**[eyuvtoppm](https://linux.die.net/man/1/eyuvtoppm)** (1), **[ppmtoyuv](https://linux.die.net/man/1/ppmtoyuv)** (1), **ppm** (1)

## Referenced By

**[ppmtoyuvsplit](https://linux.die.net/man/1/ppmtoyuvsplit)** (1)