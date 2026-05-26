---
title: "pnmtoddif(1): Convert PNM image to DDIF format - Linux man page"
source: "https://linux.die.net/man/1/pnmtoddif"
---

# pnmtoddif(1) - Linux man page

## Name

pnmtoddif - Convert a PNM image to DDIF format

## Synopsis

**pnmtoddif** [ **-resolution** *x y* ] [ *pnmfile* [ *ddiffile* ]]

## Description

This program is part of **Netpbm** (1).

**pnmtoddif** takes a PNM image and converts it into a DDIF image file.

**pnmtoddif** writes PBM format (bitmap) data as a 1 bit DDIF, PGM format data (grayscale) as an 8 bit grayscale DDIF, and PPM format (color) data as an 8,8,8 bit color DDIF. **pnmtoddif** writes any DDIF image file uncompressed. The data plane organization is interleaved by pixel.

In addition to the number of pixels in the width and height dimension, DDIF images also carry information about the size that the image should have, that is, the physical space that a pixel occupies. Netpbm images do not carry this information, hence you have to supply it externally. The default of 78 dpi has the beneficial property of not causing a resize on most Digital Equipment Corporation color monitors.

## Options

**resolution** *x y*

: The horizontal and vertical resolution of the output image in dots per inch. Default is 78 dpi.

## Arguments

*pnmfile*

: The filename for the image file in pnm format. Default is to read from Standard Input.

*ddiffile*
: The filename for the image file to be created in DDIF format. By default, **pnmtoddif** writes to Standard Output.

## Author

Burkhard Neidecker-Lutz, Digital Equipment Corporation, CEC Karlsruhe *[neideck@nestvx.enet.dec.com](mailto:neideck@nestvx.enet.dec.com)*