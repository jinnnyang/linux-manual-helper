---
title: psfstriptable(1) - Linux man page
source: "https://linux.die.net/man/1/psfstriptable"
---

# psfstriptable(1) - Linux man page

## Name

psfstriptable - remove the embedded Unicode character table from a console font

## Synopsis

**psfstriptable** *fontfile outfile*

## Description

**psfstriptable** reads a .psf format console font from *fontfile* , removes the embedded Unicode font table if there is one, and writes the result to *outfile* . An input file name of "-" denotes standard input, and an output file name of "-" denotes standard output.

## See Also

**[setfont](https://linux.die.net/man/8/setfont)** (8), **[psfaddtable](https://linux.die.net/man/1/psfaddtable)** (1), **[psfgettable](https://linux.die.net/man/1/psfgettable)** (1), **[psfxtable](https://linux.die.net/man/1/psfxtable)** (1)