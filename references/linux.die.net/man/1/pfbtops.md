---
title: pfbtops(1) - Linux man page
source: "https://linux.die.net/man/1/pfbtops"
---

# pfbtops(1) - Linux man page

## Name

pfbtops - translate a PostScript font in .pfb format to ASCII

## Synopsis

**pfbtops** [ *pfb_file* ]

## Description

**pfbtops** translates a PostScript font in **.pfb** format to ASCII. If *pfb_file* is omitted the pfb file will be read from the standard input. The ASCII format PostScript font will be written on the standard output. PostScript fonts for MS-DOS are normally supplied in **.pfb** format.

The resulting ASCII format PostScript font can be used with groff. It must first be listed in **/usr/share/groff/1.18.1.4/font/devps/download** .

## See Also

***[grops](https://linux.die.net/man/1/grops)** (1)*

## Referenced By

**[groff](https://linux.die.net/man/1/groff)** (1)