---
title: pf2afm(1) - Linux man page
source: "https://linux.die.net/man/1/pf2afm"
---

# pf2afm(1) - Linux man page

## Name

pf2afm - Make an AFM file from Postscript (PFB/PFA/PFM) font files using ghostscript

## Synopsis

**pf2afm** *fontfilename*

## Description

This script invokes ***[gs](https://linux.die.net/man/1/gs)** (1)* to make an AFM file from PFB / PFA and (optionally) PFM files. Output goes to *fontfilename.afm* , which must not already exist.

## See Also

***[gs](https://linux.die.net/man/1/gs)** (1)*  
pf2afm.ps in the Ghostscript lib directory.

## Version

This document was last revised for Ghostscript version 8.70.

## Author

Artifex Software, Inc. are the primary maintainers of Ghostscript. This manpage by George Ferguson.