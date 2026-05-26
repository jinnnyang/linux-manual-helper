---
title: "dviconcat(1): concatenate DVI files - Linux man page"
source: "https://linux.die.net/man/1/dviconcat"
---

# dviconcat(1) - Linux man page

## Name

dviconcat - concatenate DVI files

## Synopsis

**dviconcat** [ **-m** *magnification* ] [ **-o** *outfile* ] *list of files*

## Description

*Dviconcat* concatenates the named *file* s (or standard input, if no file names are given) onto the standard output or the given *outfile* , creating a new DVI file usable by any of the TeX conversion programs, or even by *dviconcat* itself.

The magnification of the output file is the same as that of the first input file unless the **-m** option is given. When *dviconcat* changes the magnification of any input file, it prints a warning to this effect.

## Author

Chris Torek, University of Maryland

## See Also

***[dviselect](https://linux.die.net/man/1/dviselect)** (1)* , ***[latex](https://linux.die.net/man/1/latex)** (1)* , ***[tex](https://linux.die.net/man/1/tex)** (1)*  
*MC-TeX User's Guide*

## Bugs

The program should be called *dvicat* , but that name was taken (for the driver for the C/A/T typesetter).

## Referenced By

**[dvibook](https://linux.die.net/man/1/dvibook)** (1), **[dvitodvi](https://linux.die.net/man/1/dvitodvi)** (1)