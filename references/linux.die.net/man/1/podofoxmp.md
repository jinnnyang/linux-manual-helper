---
title: podofoxmp(1) - Linux man page
source: "https://linux.die.net/man/1/podofoxmp"
---

# podofoxmp(1) - Linux man page

## Name

podofoxmp - Modify or extract XMP information from a PDF file

## Synopsis

**podofoxmp** [inputfile] [xmpfile outputfile]

## Description

**podofoxmp** is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. It can extract or modify XMP information in a PDF file.

## Options

**[inputfile]**

> Input PDF file. This is the only option needed to extract the XMP information from a PDF file.

**[xmpfile]**

> Optional file that provides PDF XMP structure. It must be used in conjuction with an [outputfile].

**[outputfile]**

> Output PDF file. It is only used in conjuction with an [xmpfile].

## See Also

***[podofobox](https://linux.die.net/man/1/podofobox)** (1)* , ***podofocolor** (1)* , ***[podofocountpages](https://linux.die.net/man/1/podofocountpages)** (1)* , ***[podofocrop](https://linux.die.net/man/1/podofocrop)** (1)* , ***[podofoencrypt](https://linux.die.net/man/1/podofoencrypt)** (1)* , ***podofogc** (1)* , ***[podofoimg2pdf](https://linux.die.net/man/1/podofoimg2pdf)** (1)* , ***[podofoimgextract](https://linux.die.net/man/1/podofoimgextract)** (1)* , ***[podofoimpose](https://linux.die.net/man/1/podofoimpose)** (1)* , ***[podofoincrementalupdates](https://linux.die.net/man/1/podofoincrementalupdates)** (1)* , ***[podofomerge](https://linux.die.net/man/1/podofomerge)** (1)* , ***[podofopages](https://linux.die.net/man/1/podofopages)** (1)* , ***[podofopdfinfo](https://linux.die.net/man/1/podofopdfinfo)** (1)* , ***[podofotxt2pdf](https://linux.die.net/man/1/podofotxt2pdf)** (1)* , ***[podofotxtextract](https://linux.die.net/man/1/podofotxtextract)** (1)* , ***[podofouncompress](https://linux.die.net/man/1/podofouncompress)** (1)*

## Authors

PoDoFo is written by Dominik Seichter <[domseichter@web.de](mailto:domseichter@web.de)> and others.

This manual page was written by Oleksandr Moskalenko <[malex@debian.org](mailto:malex@debian.org)> for the Debian Project (but may be used by others).