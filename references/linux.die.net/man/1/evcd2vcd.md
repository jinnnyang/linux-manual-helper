---
title: "evcd2vcd(1): Converts EVCD files to VCD files - Linux man page"
source: "https://linux.die.net/man/1/evcd2vcd"
---

# evcd2vcd(1) - Linux man page

## Name

evcd2vcd - Converts EVCD files to VCD files

## Syntax

evcd2vcd [ *option* ]... [ *EVCDFILE* ]

## Description

Converts EVCD files with bidirectional port definitions to VCD files with separate in and out ports.

## Options

**-f,--filename** < *filename* >
: Specify EVCD input filename.

**-h,--help**
: Show help screen.

## Examples

Note that you should specify dumpfile.vcd directly or use "-" for stdin.

evcd2vcd dumpfile.evcd
: VCD is emitted to stdout.

## Authors

Anthony Bybell <[bybell@nc.rr.com](mailto:bybell@nc.rr.com)>

## See Also

***[vcd2fst](https://linux.die.net/man/1/vcd2fst)** (1) **[fst2vcd](https://linux.die.net/man/1/fst2vcd)** (1) **[vcd2lxt](https://linux.die.net/man/1/vcd2lxt)** (1) **[vcd2lxt2](https://linux.die.net/man/1/vcd2lxt2)** (1) **[lxt2vcd](https://linux.die.net/man/1/lxt2vcd)** (1) **[vcd2vzt](https://linux.die.net/man/1/vcd2vzt)** (1) **[vzt2vcd](https://linux.die.net/man/1/vzt2vcd)** (1) **[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*