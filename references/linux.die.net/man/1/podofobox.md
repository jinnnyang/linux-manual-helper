---
title: "podofobox(1): modify colors in PDF file - Linux man page"
source: "https://linux.die.net/man/1/podofobox"
---

# podofobox(1) - Linux man page

## Name

podofocolor - modify colors in a PDF file.

## Synopsis

**podofocolor** [converter] [inputfile] [outpufile]

## Description

**podofocolor** is one of the command line tools from the PoDoFo library that provide several useful operations to work with colors in PDF files. It can parse and/or modify all colors or colorspaces in a PDF file. The modifications can be defined via C++ or a Lua script. Custom conversions like onvert all colors to grayscaleare included. Please note that only colors of vector objects on pages and in XObjects are affected. This tool does not transform colos in images at the moment.

## Converters

[converter] can be any of

> dummy - Convert all colors to red. Just a dummy and test implementation which serves as an example for developers. grayscale - Convert all colors of vector objects in a PDF to grayscale. lua - Convert all colors based on a Lua description. A lua script has to be passed as an additional parameter.

## See Also

***podofocolor** (1)* , ***[podofocountpages](https://linux.die.net/man/1/podofocountpages)** (1)* , ***[podofocrop](https://linux.die.net/man/1/podofocrop)** (1)* , ***[podofoencrypt](https://linux.die.net/man/1/podofoencrypt)** (1)* , ***podofogc** (1)* , ***[podofoimg2pdf](https://linux.die.net/man/1/podofoimg2pdf)** (1)* , ***[podofoimgextract](https://linux.die.net/man/1/podofoimgextract)** (1)* , ***[podofoimpose](https://linux.die.net/man/1/podofoimpose)** (1)* , ***[podofomerge](https://linux.die.net/man/1/podofomerge)** (1)* , ***[podofoincrementalupdates](https://linux.die.net/man/1/podofoincrementalupdates)** (1)* , ***[podofopages](https://linux.die.net/man/1/podofopages)** (1)* , ***[podofopdfinfo](https://linux.die.net/man/1/podofopdfinfo)** (1)* , ***[podofotxt2pdf](https://linux.die.net/man/1/podofotxt2pdf)** (1)* , ***[podofotxtextract](https://linux.die.net/man/1/podofotxtextract)** (1)* , ***[podofouncompress](https://linux.die.net/man/1/podofouncompress)** (1)* , ***[podofoxmp](https://linux.die.net/man/1/podofoxmp)** (1)*

## Author

PoDoFo is written by Dominik Seichter <[domseichter@web.de](mailto:domseichter@web.de)> and others.

This manual page was written by Dominik Seichter <[domseichter@web.de](mailto:domseichter@web.de)> for the PoDoFo Project (but may be used by others).