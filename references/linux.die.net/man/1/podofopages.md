---
title: podofopages(1) - Linux man page
source: "https://linux.die.net/man/1/podofopages"
---

# podofopages(1) - Linux man page

## Name

podofopages - move and delete pages in a PDF document

## Synopsis

**podofopages** [--delete] [--move] [inputfile] [outputfile]

## Description

**podofopages** is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. It can move and delete pages in a PDF document.

## Options

**--delete NUMBER**

> Deletes the page NUMBER (number is 0-based). The page will not really be deleted from the PDF. It is only removed from the so called pagestree and therefore becomes hidden. The content of the page can still be retrieved from the document though.

**--move FROM TO**

> Moves a page FROM TO in the document (FROM and TO are 0-based).

## See Also

***[podofobox](https://linux.die.net/man/1/podofobox)** (1)* , ***podofocolor** (1)* , ***[podofocountpages](https://linux.die.net/man/1/podofocountpages)** (1)* , ***[podofocrop](https://linux.die.net/man/1/podofocrop)** (1)* , ***[podofoencrypt](https://linux.die.net/man/1/podofoencrypt)** (1)* , ***podofogc** (1)* , ***[podofoimg2pdf](https://linux.die.net/man/1/podofoimg2pdf)** (1)* , ***[podofoimgextract](https://linux.die.net/man/1/podofoimgextract)** (1)* , ***[podofoimpose](https://linux.die.net/man/1/podofoimpose)** (1)* , ***[podofoincrementalupdates](https://linux.die.net/man/1/podofoincrementalupdates)** (1)* , ***[podofomerge](https://linux.die.net/man/1/podofomerge)** (1)* , ***[podofopdfinfo](https://linux.die.net/man/1/podofopdfinfo)** (1)* , ***[podofotxt2pdf](https://linux.die.net/man/1/podofotxt2pdf)** (1)* , ***[podofotxtextract](https://linux.die.net/man/1/podofotxtextract)** (1)* , ***[podofouncompress](https://linux.die.net/man/1/podofouncompress)** (1)* , ***[podofoxmp](https://linux.die.net/man/1/podofoxmp)** (1)*

## Authors

PoDoFo is written by Dominik Seichter <[domseichter@web.de](mailto:domseichter@web.de)> and others.

This manual page was written by Oleksandr Moskalenko <[malex@debian.org](mailto:malex@debian.org)> for the Debian Project (but may be used by others).