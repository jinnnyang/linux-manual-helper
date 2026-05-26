---
title: gemtopnm(1) - Linux man page
source: "https://linux.die.net/man/1/gemtopnm"
---

# gemtopnm(1) - Linux man page

## Name

gemtopnm - convert a GEM .img file into a PNM image

## Synopsis

**gemtopnm** [ **-d** ] [ *gemfile* ]

## Description

This program is part of **Netpbm** (1).

**gemtopnm** reads a GEM .img file, either the one plane (black/white) or four plane (16 color) varieety, as input and produces a PBM or PPM file as output, depending on whether the input is one or four plane.

The input file is *gemfile* if you specify that argument, or Standard Input otherwise. Output is to Standard Output.

## Options

**-d**

Produce output describing the contents of the .img file.

## See Also

**[pbmtogem](https://linux.die.net/man/1/pbmtogem)** (1), **pnm** (1)

## Author

Copyright © 1988 Diomidis D. Spinellis ( *[dds@cc.ic.ac.uk](mailto:dds@cc.ic.ac.uk)* ).

## Referenced By

**[gemtopbm](https://linux.die.net/man/1/gemtopbm)** (1)