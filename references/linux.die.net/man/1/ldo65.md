---
title: "ldo65(1): linker for o65 object files - Linux man page"
source: "https://linux.die.net/man/1/ldo65"
---

# ldo65(1) - Linux man page

## Name

ldo65 - linker for o65 object files

## Synopsis

**ldo65** [ *OPTION* ]... *FILE* ...

## Description

**ldo65** is a linker for files in the 'o65' object format, formerly **ld65** but renamed to avoid conflicts with the **cc65** package (a separate product).

## Options

**-b? addr**
: Relocate segment **?** to **addr** . **?** must be either t, d, b or z to indicate the text, data, bss or zero segment respectively. See the ***[xa](https://linux.die.net/man/1/xa)** (1)* man page for an explanation.

**-o filename**
: Set output filename. The default is **a.o65** .

**-G**
: Suppress writing of globals.

**--help**
: Show summary of options.

**--version**
: Show version of program.

## See Also

***[file65](https://linux.die.net/man/1/file65)** (1)* , ***[printcbm](https://linux.die.net/man/1/printcbm)** (1)* , ***[reloc65](https://linux.die.net/man/1/reloc65)** (1)* , ***[uncpk](https://linux.die.net/man/1/uncpk)** (1)* , ***dxa** (1)* , ***[xa](https://linux.die.net/man/1/xa)** (1)*

## Author

This manual page was written by David Weinehall <[tao@acc.umu.se](mailto:tao@acc.umu.se)> and Cameron Kaiser <[ckaiser@floodgap.com](mailto:ckaiser@floodgap.com)>. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2006 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.

## Website

[http://www.floodgap.com/retrotech/xa/](http://www.floodgap.com/retrotech/xa/)