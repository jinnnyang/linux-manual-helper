---
title: "lxt2vcd(1): Coverts LXT2 files to VCD - Linux man page"
source: "https://linux.die.net/man/1/lxt2vcd"
---

# lxt2vcd(1) - Linux man page

## Name

lxt2vcd - Coverts LXT2 files to VCD

## Syntax

lxt2vcd [ *option* ]... [ *LXT2FILE* ]

## Description

Converts LXT2 files to VCD files on stdout. Note that "regular" LXT2 files will convert to VCD files with monotonically increasing time values. LXT2 files which are dumped with the "partial" option (to speed up access in wave viewers) will dump with monotonically increasing time values per 2k block of nets. This may be fixed in later versions of *lxt2vcd* .

## Options

**-l,--lxtname** < *filename* >
: Specify LXT2 input filename.

**-f,--flatearth**
: Emit flattened hierarchies.

**-n,--notruncate**
: Do not shorten bitvectors. This disables binary value compression as described in the IEEE-1364 specification. (i.e., all values except for '1' left propagate as a sign bit on vectors which do not fill up their entire declared width)

**-h,--help**
: Display help then exit.

## Examples

To run this program the standard way type:

lxt2vcd filename.lxt
: The VCD conversion is emitted to stdout.

## Limitations

*lxt2vcd* does not re-create glitches as these are coalesced together into one value change during the writing of the LXT2 file.

## Authors

Anthony Bybell <[bybell@nc.rr.com](mailto:bybell@nc.rr.com)>

## See Also

***[vcd2lxt2](https://linux.die.net/man/1/vcd2lxt2)** (1) **[vcd2lxt](https://linux.die.net/man/1/vcd2lxt)** (1) **[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*

## Referenced By

**[evcd2vcd](https://linux.die.net/man/1/evcd2vcd)** (1), **[lxt2miner](https://linux.die.net/man/1/lxt2miner)** (1), **[vcd2fst](https://linux.die.net/man/1/vcd2fst)** (1), **[vcd2vzt](https://linux.die.net/man/1/vcd2vzt)** (1), **[vzt2vcd](https://linux.die.net/man/1/vzt2vcd)** (1), **[vztminer](https://linux.die.net/man/1/vztminer)** (1)