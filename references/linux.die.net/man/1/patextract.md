---
title: "patextract(1): Extract part of PNG image file - Linux man page"
source: "https://linux.die.net/man/1/patextract"
---

# patextract(1) - Linux man page

## Name

patextract - Extract a part of a PNG image file

## Synopsis

**patextract** *infile x y width height*

## Description

**patextract** is a program that extracts a part of a PNG image file and output that part in PAT format.

infile.png is an RGB or RGBA PNG file; the resulting part of the image is written in PAT format to stdout. The file can be used with *****[visgrep](https://linux.die.net/man/1/visgrep)** (1)*** to scrape screen content.

## Options

This command does not have any options.

## See Also

***[pat2ppm](https://linux.die.net/man/1/pat2ppm)** (1)* , ***patextract** (1)* , ***[rgb2pat](https://linux.die.net/man/1/rgb2pat)** (1)* , ***[visgrep](https://linux.die.net/man/1/visgrep)** (1)* , ***[xte](https://linux.die.net/man/1/xte)** (1)* .

## Author

**png2pat** was written by Steve Slaven <[bpk@hoopajoo.net](mailto:bpk@hoopajoo.net)>.

This manual page was written by Aurelien Jarno <[aurel32@debian.org](mailto:aurel32@debian.org)>, for the Debian project (but may be used by others).

## Referenced By

**[png2pat](https://linux.die.net/man/1/png2pat)** (1), **[xautomation](https://linux.die.net/man/7/xautomation)** (7), **[xmousepos](https://linux.die.net/man/1/xmousepos)** (1)