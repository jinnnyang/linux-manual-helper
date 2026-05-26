---
title: "mrftopbm(1): convert MRF image to PBM format - Linux man page"
source: "https://linux.die.net/man/1/mrftopbm"
---

# mrftopbm(1) - Linux man page

## Name

mrftopbm - convert an MRF image to PBM format

## Synopsis

**mrftopbm** [ **-a** ] [ *input.mrf* ]

## Description

This program is part of **Netpbm** (1).

**mrftopbm** converts an MRF image to PBM format.

**mrftopbm** takes the MRF image from the file named by the *input.mrf* argument, or Standard Input if you don't specify *input.mrf* . The output goes to Standard Output.

For more information about mrf, see **the** MRF specification (1).

## Options

**-a**

causes **mrftopbm** to include the edges, if any, in the output PBM. This may help when debugging a compressor's edge optimization.

## Author

Russell Marks.

## See Also

**[pbmtomrf](https://linux.die.net/man/1/pbmtomrf)** (1), **pbm** (1), **[mrf](https://linux.die.net/man/1/mrf)** (1)