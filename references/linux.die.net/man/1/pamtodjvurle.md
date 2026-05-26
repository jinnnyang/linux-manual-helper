---
title: pamtodjvurle(1) - Linux man page
source: "https://linux.die.net/man/1/pamtodjvurle"
---

# pamtodjvurle(1) - Linux man page

## Name

pamtodjvurle - convert a Netpbm image to DjVu Color RLE format

## Synopsis

**pamtodjvurle**

[ **-transparent** *color* ] [ *netpbmfile* [ *rlefile* ]]

Mininum unique abbreviation of options in acceptable.

## Description

This program is part of **Netpbm** (1).

**pamtodjvurle** reads a Netpbm image (PNM or PAM equivalent of PNM) as input and produces DjVu Color RLE format as output.

## Options

**-transparent** *colorname*

: 
  This option indicates which color in the image should be considered transparent.
  
  Specify the color ( *color* ) as described for the argument of the **ppm_parsecolor()** library routine .
  
  Default is 'white'.

## See Also

**[pbmtodjvurle](https://linux.die.net/man/1/pbmtodjvurle)** (1) **pam** (1)

## History

**pamtodjvurle** was new in Netpbm 10.22 (April 2004) but a program that did almost the same thing, called **ppmtodjvurle** , was in Netpbm 10.21 (March 2004). The latter was written and contributed to Netpbm by Scott Pakin <scott+[pbm@pakin.org](mailto:pbm@pakin.org)>. **pamtodjvurle** uses techniques taken from **ppmtodjvurle** , but no code is copied between them.