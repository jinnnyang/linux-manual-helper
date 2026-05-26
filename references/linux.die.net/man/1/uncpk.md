---
title: "uncpk(1): manage c64 cpk archives - Linux man page"
source: "https://linux.die.net/man/1/uncpk"
---

# uncpk(1) - Linux man page

## Name

uncpk - manage c64 cpk archives

## Synopsis

**uncpk** [ *OPTION* ]... *FILE* ...

## Description

**uncpk** is an archive tool for Commodore 64 .cpk-format archives.

## Options

**c**
: Create an archive.

**x**
: Extract from an archive.

**l**
: List contents of archive.

**a**
: Add a file to the archive.

**v**
: Verbose output.

**--help**
: Show summary of options.

**--version**
: Show version of program.

## Examples

**uncpk c foo.cpk bar**
: Create archive **foo.cpk** with the single file **bar** inside it.

**uncpk a foo.cpk bar**
: Add file **bar** to archive **foo.cpk** (which must already exist).

**uncpk x foo.cpk**
: Extract all files from archive **foo.cpk** .

**uncpk l foo.cpk**
: List contents of archive **foo.cpk** .

## See Also

***[file65](https://linux.die.net/man/1/file65)** (1)* , ***[ldo65](https://linux.die.net/man/1/ldo65)** (1)* , ***[printcbm](https://linux.die.net/man/1/printcbm)** (1)* , ***[reloc65](https://linux.die.net/man/1/reloc65)** (1)* , ***dxa** (1)* , ***[xa](https://linux.die.net/man/1/xa)** (1)*

## Author

This manual page was written by David Weinehall <[tao@acc.umu.se](mailto:tao@acc.umu.se)> and Cameron Kaiser <[ckaiser@floodgap.com](mailto:ckaiser@floodgap.com)>. Original xa package (C)1989-1997 Andre Fachat. Additional changes (C)1989-2006 Andre Fachat, Jolse Maginnis, David Weinehall and Cameron Kaiser. The current maintainer is Cameron Kaiser.

## Website

[http://www.floodgap.com/retrotech/xa/](http://www.floodgap.com/retrotech/xa/)