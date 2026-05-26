---
title: "reloc65(1): relocator for o65 object files - Linux man page"
source: "https://linux.die.net/man/1/reloc65"
---

# reloc65(1) - Linux man page

## Name

reloc65 - relocator for o65 object files

## Synopsis

**reloc65** [ *OPTION* ]... *FILE* ...

## Description

**reloc65** is a relocator for files in the **o65** object format.

## Options

**-o filename**
: Set output filename. The default is **a.o65** .

**-b? addr**
: Relocate segment **?** to **addr** . **?** should be t, d, b or z to represent the text, data, bss or zero segment respectively. See the ***[xa](https://linux.die.net/man/1/xa)** (1)* man page for an explanation.

**-x?**
: Extract segment **?** from the file instead of writing back the whole file. Valid arguments are t and d for the text or data segment respectively. Not valid for bss or zero.

**-X**
: Extract text and data segment together from the file instead of writing back the whole file. Relocating data segment to the end of the text segment (ignoring the -xd option) before extracting.

**--help**
: Show summary of options.

**--version**
: Show version of program.

## See Also

***[file65](https://linux.die.net/man/1/file65)** (1)* , ***[ldo65](https://linux.die.net/man/1/ldo65)** (1)* , ***[printcbm](https://linux.die.net/man/1/printcbm)** (1)* , ***[uncpk](https://linux.die.net/man/1/uncpk)** (1)* , ***dxa** (1)* , ***[xa](https://linux.die.net/man/1/xa)** (1)*

## Author

This manual page was written by David Weinehall <[tao@acc.umu.se](mailto:tao@acc.umu.se)> and Cameron Kaiser <[ckaiser@floodgap.com](mailto:ckaiser@floodgap.com)>. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2006 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.

## Website

[http://www.floodgap.com/retrotech/xa/](http://www.floodgap.com/retrotech/xa/)