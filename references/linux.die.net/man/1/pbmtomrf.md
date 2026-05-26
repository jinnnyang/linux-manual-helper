---
title: "pbmtomrf(1): convert PBM format image to MRF - Linux man page"
source: "https://linux.die.net/man/1/pbmtomrf"
---

# pbmtomrf(1) - Linux man page

## Name

pbmtomrf - convert a PBM format image to MRF

## Synopsis

**pbmtomrf**

[ *pbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pbmtomrf** converts a PBM image to MRF format.

For more information about mrf, see **the** MRF specification (1).

**pbmtomrf** takes the PBM image from the file named by the *input.pbm* argument, or Standard Input if you don't specify *input.pbm* . The output goes to Standard Output.

The compression of the edges of pictures with width and/or height not an exact multiple of 64 is not optimal in all cases.

## Options

none.

## Author

Russell Marks.

## See Also

**pbmtomrf** (1), **pbm** (1), **[mrf](https://linux.die.net/man/1/mrf)** (1)

## Referenced By

**[mrftopbm](https://linux.die.net/man/1/mrftopbm)** (1)