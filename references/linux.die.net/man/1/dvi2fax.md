---
title: dvi2fax(1) - Linux man page
source: "https://linux.die.net/man/1/dvi2fax"
---

# dvi2fax(1) - Linux man page

## Name

dvi2fax - convert a TeX DVI file to G3 fax format

## Synopsis

**dvi2fax** [ **-hi** | **-lo** ] *file* [.dvi] [ *options for dvips* ]

## Description

**dvi2fax** uses ***[dvips](https://linux.die.net/man/1/dvips)** (1)* to convert a TeX DVI file to PostScript, then ***[gs](https://linux.die.net/man/1/gs)** (1)* to convert the PostScript to G3 fax file format.

## Options

**-hi** use high fax resolution (204x196 dpi) (default).

**-lo** use low fax resolution (204x98).

**dvips** options can follow the file name.

## Example

Example: dvi2fax foo -l 2

## See Also

***[dvips](https://linux.die.net/man/1/dvips)** (1)* , ***[gs](https://linux.die.net/man/1/gs)** (1)* .