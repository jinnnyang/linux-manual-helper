---
title: psfgettable(1) - Linux man page
source: "https://linux.die.net/man/1/psfgettable"
---

# psfgettable(1) - Linux man page

## Name

psfgettable - extract the embedded Unicode character table from a console font

## Synopsis

**psfgettable** *fontfile* [ *outfile* ]

## Description

**psfgettable** extracts the embedded Unicode character table from a .psf format console font into a human readable ASCII file of the format used by **[psfaddtable](https://linux.die.net/man/1/psfaddtable)** (1). If the font file name is a single dash (-), the font is read from standard input.

## See Also

**[setfont](https://linux.die.net/man/8/setfont)** (8), **[psfaddtable](https://linux.die.net/man/1/psfaddtable)** (1), **[psfstriptable](https://linux.die.net/man/1/psfstriptable)** (1), **[psfxtable](https://linux.die.net/man/1/psfxtable)** (1)