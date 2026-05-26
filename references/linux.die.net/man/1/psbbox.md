---
title: psbbox(1) - Linux man page
source: "https://linux.die.net/man/1/psbbox"
---

# psbbox(1) - Linux man page

## Name

psbbox.sh - Replace BoundingBox line in PostScript files by "real" BoundingBox

## Synopsis

**psbbox.sh** *file* ...

## Description

This program replaces the BoundingBox line in all PostScript files specified on the command line by a BoundingBox determined by the bbox modules of Ghostscript.

## Known Limitations

Works only for single-page PostScript files. Other limitations are the limitations of the Ghostscript bbox module.  
EPS Ghostscript 7.07 occasionally produces no BoundingBox at all. Try using AFPL Ghostscript 8.00 or later instead.

## Obsolete

With the production of **ps2raster** , this script became obsolete.

## See Also

***[gmt](https://linux.die.net/man/1/gmt)** (1)* , ***[ps2raster](https://linux.die.net/man/1/ps2raster)** (1)*