---
title: "vcd2fst(1): Converts VCD files to FST files - Linux man page"
source: "https://linux.die.net/man/1/vcd2fst"
---

# vcd2fst(1) - Linux man page

## Name

vcd2fst - Converts VCD files to FST files

## Syntax

vcd2fst [ *option* ]... [ *VCDFILE* ] [ *FSTFILE* ]

## Description

Converts VCD files to FST files.

## Options

**-v,--vcdname** < *filename* >
: Specify VCD input filename.

**-f,--fstname** < *filename* >
: Specify FST output filename.

**-F,--fastpack**
: Indicates that fastlz should be used instead of gzip for block data.

**-c,--compress**
: Indicates that the entire file should be run through gzip on close. This results in much smaller files at the expense of a one-time decompression penalty on file open during reads.

**-h,--help**
: Show help screen.

## Examples

Note that you should specify dumpfile.vcd directly or use "-" for stdin.

vcd2fst dumpfile.vcd dumpfile.fst --compress
: This indicates that the FST file should be post-compressed on close.

## Authors

Anthony Bybell <[bybell@nc.rr.com](mailto:bybell@nc.rr.com)>

## See Also

***[fst2vcd](https://linux.die.net/man/1/fst2vcd)** (1) **[vcd2lxt](https://linux.die.net/man/1/vcd2lxt)** (1) **[vcd2lxt2](https://linux.die.net/man/1/vcd2lxt2)** (1) **[lxt2vcd](https://linux.die.net/man/1/lxt2vcd)** (1) **[vcd2vzt](https://linux.die.net/man/1/vcd2vzt)** (1) **[vzt2vcd](https://linux.die.net/man/1/vzt2vcd)** (1) **[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*

## Referenced By

**[evcd2vcd](https://linux.die.net/man/1/evcd2vcd)** (1)