---
title: "ppmtoppm(1): copy PPM image - Linux man page"
source: "https://linux.die.net/man/1/ppmtoppm"
---

# ppmtoppm(1) - Linux man page

## Name

ppmtoppm - copy PPM image

## Synopsis

**ppmtoppm**

## Description

This program is part of **Netpbm** (1).

**ppmtoppm** simply copies a PPM image from Standard Input to Standard Output. This may seem an unnecessary duplication of **cat** , but remember that a PPM program can read a PBM or PGM image, and the right kind of PAM, as if it were PPM. So **ppmtoppm** can read either a PBM, PGM, or PPM image and produce a PPM image as output.

Even that is of limited usefulness because of the fact that almost any program to which you would feed the resulting PPM image could also just take the original image directly. However, sometimes you really need a true PPM image.

When you know you have a PGM image and want a PPM image, **pgmtoppm** is a more general way to do that conversion. When you know you have a PBM image, use that and **pbmtopgm** .

## See Also

**[pgmtopgm](https://linux.die.net/man/1/pgmtopgm)** (1), **[pamtopam](https://linux.die.net/man/1/pamtopam)** (1), **[pamtopnm](https://linux.die.net/man/1/pamtopnm)** (1), **[pgmtoppm](https://linux.die.net/man/1/pgmtoppm)** (1), **[pbmtopgm](https://linux.die.net/man/1/pbmtopgm)** (1), **ppm** (1), **ppm** (1), **ppm** (1),

## History

This program was added to Netpbm in Release 10.9 (September 2002).

## Referenced By

**[pnmtopnm](https://linux.die.net/man/1/pnmtopnm)** (1)