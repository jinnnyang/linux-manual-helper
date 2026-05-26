---
title: binfile(1) - Linux man page
source: "https://linux.die.net/man/1/binfile"
---

# binfile(1) - Linux man page

## Name

im_binfile - convert raw binary files to VIPS format

## Synopsis

**binfile in out xs ys b**

## Description

**binfile** expects as input a raw UNIX file with its filename held by the string in and writes it to the vasari image file out by filling properly the header details. It is expected that the file has sizes xs by ys and has b bands. It is an error if the file in has less than xs*ys*b data. The program is unable to check whether the supplied xs, ys and b are correct.

## See Also

***[im_binfile](https://linux.die.net/man/3/im_binfile)** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 11/04/1990