---
title: "pfb2pfa(1): convert type1 pfb file into pfa - Linux man page"
source: "https://linux.die.net/man/1/pfb2pfa"
---

# pfb2pfa(1) - Linux man page

## Name

pfb2pfa - convert a type1 pfb file (binary MSDOS) into a pfa (ASCII)

## Synopsis

pfb2pfa [-v] pfbfile [pfafile]

## Description

Program converts a binary MSDOS representation for a type1 PostScript font into a readable ASCII version. The MSDOS newline (\r) is converted into the UNIX newline (\n). The output is written in a file whose name is the name that is provided on the command line or the basename of the input file plus extension ".pfa".

With the -v option you get some information about what the program is doing.

## Author

```
Piet Tutelaers <rcpt@urc.tue.nl>
```