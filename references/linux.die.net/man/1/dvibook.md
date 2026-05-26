---
title: dvibook(1) - Linux man page
source: "https://linux.die.net/man/1/dvibook"
---

# dvibook(1) - Linux man page

## Name

dvibook - rearrange pages in DVI file into signatures

## Synopsis

**dvibook** [ **-q** ] [ **-s *<num>*** *] [ **-i** infile ] [ **-o** outfile ] [ infile [ outfile ] ]*

## Description

*Dvibook* rearranges pages from a DVI file produced by TeX into ''signatures'' for printing books or booklets, creating a new DVI file usable by any of the TeX conversion programs.

The *-s* option selects the size of signature which will be used. The signature size is the number of sides which will be folded and bound together; the number given should be a multiple of four. The default is to use one signature for the whole file. Extra blank sides will be added if the file does not contain a multiple of four pages.

Dvibook normally prints the page numbers of the pages rearranged; the *-q* option suppresses this.

## Author

Angus Duggan, from ***[dviselect](https://linux.die.net/man/1/dviselect)** (1)* , by Chris Torek, University of Maryland

## See Also

***[dviconcat](https://linux.die.net/man/1/dviconcat)** (1)* , ***[dviselect](https://linux.die.net/man/1/dviselect)** (1)* , ***[latex](https://linux.die.net/man/1/latex)** (1)* , ***[tex](https://linux.die.net/man/1/tex)** (1)*  
*MC-TeX User's Guide*  
*The TeXbook*

## Bugs

*Dvibook* does not adjust the parameters in the postamble; however, since these values are normally used only to size certain structures in the output conversion programs, and the parameters never need to be adjusted upward, this has not proven to be a problem.

## Referenced By

**[dvitodvi](https://linux.die.net/man/1/dvitodvi)** (1)