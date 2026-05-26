---
title: tiffsplit(1) - Linux man page
source: "https://linux.die.net/man/1/tiffsplit"
---

# tiffsplit(1) - Linux man page

## Name

tiffsplit - split a multi-image TIFF into single-image TIFF files

## Synopsis

**tiffsplit** *src.tif* [ *prefix* ]

## Description

*tiffsplit* takes a multi-directory (page) TIFF file and creates one or more single-directory (page) TIFF files from it. The output files are given names created by concatenating a prefix, a lexically ordered suffix in the range [ *aaa* - *zzz* ], the suffix *.tif* (e.g. *xaaa.tif* , *xaab.tif* , *xzzz.tif* ). If a prefix is not specified on the command line, the default prefix of *x* is used.

## Options

None.

## Bugs

Only a select set of ''known tags'' is copied when splitting.

## See Also

**[tiffcp](https://linux.die.net/man/1/tiffcp)** (1), **[tiffinfo](https://linux.die.net/man/1/tiffinfo)** (1), **libtiff** (3TIFF)

Libtiff library home page: **[http://www.remotesensing.org/libtiff/](http://www.remotesensing.org/libtiff/)**

## Referenced By

**[ddjvu](https://linux.die.net/man/1/ddjvu)** (1), **[libtiff](https://linux.die.net/man/3/libtiff)** (3), **[tiffcrop](https://linux.die.net/man/1/tiffcrop)** (1)