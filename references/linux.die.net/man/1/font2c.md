---
title: font2c(1) - Linux man page
source: "https://linux.die.net/man/1/font2c"
---

# font2c(1) - Linux man page

## Name

font2c - Write PostScript Type 0 or Type 1 font as C code

## Synopsis

**font2c** *fontnames*

## Description

This script invokes ***[gs](https://linux.die.net/man/1/gs)** (1)* with the following options: **-q -dNODISPLAY -dWRITESYSTEMDICT**followed by the arguments from the command line. This will write out a PostScript Type 0 or Type 1 font as C code that can be linked with the interpreter.

## See Also

***[gs](https://linux.die.net/man/1/gs)** (1)*

## Version

This document was last revised for Ghostscript version 8.70.

## Author

Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.