---
title: "file65(1): print info for o65 object files - Linux man page"
source: "https://linux.die.net/man/1/file65"
---

# file65(1) - Linux man page

## Name

file65 - print information for o65 object files

## Synopsis

**file65** [ *OPTION* ]... *FILE* ...

## Description

**file65** prints file information for files in the o65 object format.

## Options

**-V**
: Print undefined and global labels.

**-P**
: Print the segment end addresses (suitable for the ***[xa](https://linux.die.net/man/1/xa)** (1)* command line parameter **-b** ).

**-a offset**
: Print ***[xa](https://linux.die.net/man/1/xa)** (1)* "ROMmable" parameter for another file behind this one in the same ROM, located at the specified offset.

**-A offset**
: Does the same thing as **-a** but only prints the starting address of the next file in the ROM.

**--help**
: Show summary of options.

**--version**
: Show version of program.

## See Also

***[ldo65](https://linux.die.net/man/1/ldo65)** (1)* , ***[printcbm](https://linux.die.net/man/1/printcbm)** (1)* , ***[reloc65](https://linux.die.net/man/1/reloc65)** (1)* , ***[uncpk](https://linux.die.net/man/1/uncpk)** (1)* , ***[xa](https://linux.die.net/man/1/xa)** (1)* , ***dxa** (1)*

## Author

This manual page was written by David Weinehall <[tao@acc.umu.se](mailto:tao@acc.umu.se)> and Cameron Kaiser <[ckaiser@floodgap.com](mailto:ckaiser@floodgap.com)>. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2006 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.

## Website

[http://www.floodgap.com/retrotech/xa/](http://www.floodgap.com/retrotech/xa/)