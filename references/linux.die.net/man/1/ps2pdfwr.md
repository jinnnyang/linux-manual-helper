---
title: ps2pdfwr(1) - Linux man page
source: "https://linux.die.net/man/1/ps2pdfwr"
---

# ps2pdfwr(1) - Linux man page

## Name

ps2pdfwr - Convert PostScript to PDF without specifying CompatibilityLevel, using ghostscript

## Synopsis

**ps2pdfwr** [options...] {input.[e]ps|-} [output.pdf|-]

## Description

This wrapper script invokes ***[gs](https://linux.die.net/man/1/gs)** (1)* with following arguments

**-**

**q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite**

as well as the appropriate **-dOutputFile** argument, all preceded and followed by any command-line arguments. Finally, the security option **-dSAFER** is prepended before all the other options.

The version-specific **ps2pdf** scripts all invoke this one with the addition of the respective compatibility level option.

## See Also

***[gs](https://linux.die.net/man/1/gs)** (1)* , ***[ps2pdf](https://linux.die.net/man/1/ps2pdf)** (1)*

## Version

This document was last revised for Ghostscript version 8.70.

## Author

Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.