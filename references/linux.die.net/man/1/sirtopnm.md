---
title: "sirtopnm(1): convert Solitaire file to PNM - Linux man page"
source: "https://linux.die.net/man/1/sirtopnm"
---

# sirtopnm(1) - Linux man page

## Name

sirtopnm - convert a Solitaire file to PNM

## Synopsis

**sirtopnm**

[ *sirfile* ]

## Description

This program is part of **Netpbm** (1).

**sirtopnm** reads a Solitaire Image Recorder file as input and produces a PNM image as output. The type of the output file depends on the input file - if it's an MGI TYPE 17 file, **sirtopnm** generates a PGM file. If it's an MGI TYPE 11 file, **sirtopnm** generates PPM. The program tells you which type it is writing.

## See Also

**[pnmtosir](https://linux.die.net/man/1/pnmtosir)** (1), **pnm** (1)

## Author

Copyright © 1991 by Marvin Landis.