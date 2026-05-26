---
title: type1afm(1) - Linux man page
source: "https://linux.die.net/man/1/type1afm"
---

# type1afm(1) - Linux man page

## Name

**type1afm** - create a font metrics file from a Type 1 font file

## Synopsis

**type1afm** [ **-l** ] **fontfile** [ **fontfile...** ]

## Description

This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.

**type1afm** reads in Type 1 font files specified on the command line, rasterizes them to 1000bp, and writes AFM (font metrics) files based on the observed metrics information.

The AFM file is created in the same directory as the font file, so be sure that you have write access there before running this program.

## Options

**-l**
: Write a log file

## See Also

***[getafm](https://linux.die.net/man/1/getafm)** (1)*

## Author

This manual page was David Huggins-Daines <[dhd@debian.org](mailto:dhd@debian.org)> for the Debian GNU/Linux distribution (but may be used by others)