---
title: pnmtosgi(1) - Linux man page
source: "https://linux.die.net/man/1/pnmtosgi"
---

# pnmtosgi(1) - Linux man page

## Name

pnmtosgi - convert a PNM image to a SGI image file

## Synopsis

**pnmtosgi**

[ **-verbatim** | **-rle** ]

[ **-imagename** *Name* ]

[ **pnmfile** ]

## Description

This program is part of **Netpbm** (1).

**pnmtosgi** reads a PNM image as input and produces an SGI image file as output. The SGI image will be 2-dimensional (1 channel) for PBM and PGM input, and 3-dimensional (3 channels) for PPM.

## Options

**-verbatim**

: Write an uncompressed file.

**-rle** (default)
: Write a compressed (run length encoded) file.

**-imagename** *name*
: Write the string 'name' into the imagename field of the header. The name string is limited to 79 characters. If no name is given, pnmtosgi writes 'no name' into this field.

## References

SGI Image File Format documentation (draft v0.95) by Paul Haeberli ( *[paul@sgi.com](mailto:paul@sgi.com)* ). Available via ftp at sgi.com:graphics/SGIIMAGESPEC.

## See Also

**pnm** (1), **[sgitopnm](https://linux.die.net/man/1/sgitopnm)** (1)

## Author

Copyright © 1994 by Ingo Wilken ( *[Ingo.Wilken@informatik.uni-oldenburg.de](mailto:Ingo.Wilken@informatik.uni-oldenburg.de)* )