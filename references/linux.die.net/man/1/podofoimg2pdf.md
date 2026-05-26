---
title: "podofoimg2pdf(1): Convert images to PDF files - Linux man page"
source: "https://linux.die.net/man/1/podofoimg2pdf"
---

# podofoimg2pdf(1) - Linux man page

## Name

podofoimg2pdf - Convert images to PDF files

## Synopsis

**podofoimg2pdf** [output.pdf] [-useimgsize] [image1 image2 image3 ...]

## Description

**podofoimg2pdf** is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. This tool will combine any number of images into a single PDF. This is useful for creating a document from scanned images. Large pages will be scaled to fit the page and images smaller than the defined page size will be centered.

Supported image formats:

> JPEG  
> PNG  
> TIFF

## Options

**-useimgsize**

> Use the image size as page size instead of A4

## See Also

***[podofobox](https://linux.die.net/man/1/podofobox)** (1)* , ***podofocolor** (1)* , ***[podofocountpages](https://linux.die.net/man/1/podofocountpages)** (1)* , ***[podofocrop](https://linux.die.net/man/1/podofocrop)** (1)* , ***[podofoencrypt](https://linux.die.net/man/1/podofoencrypt)** (1)* , ***podofogc** (1)* , ***[podofoimgextract](https://linux.die.net/man/1/podofoimgextract)** (1)* , ***[podofoincrementalupdates](https://linux.die.net/man/1/podofoincrementalupdates)** (1)* , ***[podofoimpose](https://linux.die.net/man/1/podofoimpose)** (1)* , ***[podofomerge](https://linux.die.net/man/1/podofomerge)** (1)* , ***[podofopages](https://linux.die.net/man/1/podofopages)** (1)* , ***[podofopdfinfo](https://linux.die.net/man/1/podofopdfinfo)** (1)* , ***[podofotxt2pdf](https://linux.die.net/man/1/podofotxt2pdf)** (1)* , ***[podofotxtextract](https://linux.die.net/man/1/podofotxtextract)** (1)* , ***[podofouncompress](https://linux.die.net/man/1/podofouncompress)** (1)* , ***[podofoxmp](https://linux.die.net/man/1/podofoxmp)** (1)*

## Authors

PoDoFo is written by Dominik Seichter <[domseichter@web.de](mailto:domseichter@web.de)> and others.

This manual page was written by Oleksandr Moskalenko <[malex@debian.org](mailto:malex@debian.org)> for the Debian Project (but may be used by others).