---
title: rgb2pat(1) - Linux man page
source: "https://linux.die.net/man/1/rgb2pat"
---

# rgb2pat(1) - Linux man page

## Name

rgb2pat - Converts an image file from 24-bit RGB to PAT format.

## Synopsis

**rgb2pat** *infile width height*

## Description

**rgb2pat** is a program that converts an image file from 24-bit RGB to PAT format.

infile is an 24-bit RGB file of width/height; the resulting .pat file is written to stdout. The file can be used with *****[visgrep](https://linux.die.net/man/1/visgrep)** (1)*** to scrape screen content.

## Options

This command does not have any options.

## See Also

***[pat2ppm](https://linux.die.net/man/1/pat2ppm)** (1)* , ***[patextract](https://linux.die.net/man/1/patextract)** (1)* , ***[png2pat](https://linux.die.net/man/1/png2pat)** (1)* , ***[visgrep](https://linux.die.net/man/1/visgrep)** (1)* , ***[xte](https://linux.die.net/man/1/xte)** (1)* .

## Author

**rgb2pat** was written by Steve Slaven <[bpk@hoopajoo.net](mailto:bpk@hoopajoo.net)>.

This manual page was written by Aurelien Jarno <[aurel32@debian.org](mailto:aurel32@debian.org)>, for the Debian project (but may be used by others).

## Referenced By

**[xautomation](https://linux.die.net/man/7/xautomation)** (7), **[xmousepos](https://linux.die.net/man/1/xmousepos)** (1)