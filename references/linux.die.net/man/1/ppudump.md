---
title: "ppudump(1): FPC Pascal unit dump program - Linux man page"
source: "https://linux.die.net/man/1/ppudump"
---

# ppudump(1) - Linux man page

## Name

ppudump - The FPC Pascal unit dump program.

## Synopsis

*ppudump* [-h] [-v[h|i|m|d|s|b|a]] ppu-file1 ppufile2 ...

## Description

**ppudump** writes the contents of a Free Pascal unit file to standard output. It gives a listing of all definitions in the unit file. The format of the listing can be controlled by the options.

## Usage

You can invoke ppudump with as arguments the names of the units that you want to dump. You need not specify a extension, by default *.ppu* is assumed. The output goes to standard output.

## Options

**ppudump** has only two options:

**-h**
: shows a short help screen.

**-v** *xxx*
: Controls the level of verbosity. *xxx* is any combination of the following letters:

*a*
: Shows all information stored in the PPU file.

*b*
: Shows the browser information in the PPU file (if present).

*d*
: Shows the definitions in the PPU file.

*h*
: Shows the header information in the PPU file.

*i*
: Shows only interface information, implementation information is not shown.

*m*
: Shows only implementation information, interface interface is not shown.

*s*
: Shows the symbols stored in the PPU file.

## See Also

***[ppc386](https://linux.die.net/man/1/ppc386)** (1)*
: ***[ppumove](https://linux.die.net/man/1/ppumove)** (1)*

## Referenced By

**[fp](https://linux.die.net/man/1/fp)** (1), **[fpc](https://linux.die.net/man/1/fpc)** (1), **[ptop](https://linux.die.net/man/1/ptop)** (1), **[ptop.cfg](https://linux.die.net/man/5/ptop.cfg)** (5)