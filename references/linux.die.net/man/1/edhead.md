---
title: "edhead(1): Edit header of FITS/IRAF image file - Linux man page"
source: "https://linux.die.net/man/1/edhead"
---

# edhead(1) - Linux man page

## Name

edhead - Edit header of FITS or IRAF image file

## Synopsis

edhead [options] FITS or IRAF **file** (s)

## Description

Edit the header of the specified image file using the editor defined by the EDITOR environment variable. *edhead* takes care of trailing spaces so they can be ignored while using the editor.

## Options

**-e <editor path>**
: Set editor, overiding environment EDITOR

**-n**
: Write a new file with .e before the file type extension. The default is to overwrite the input file

**-v**
: List processing steps

## Author

Doug Mink, SAO ([dmink@cfa.harvard.edu](mailto:dmink@cfa.harvard.edu))