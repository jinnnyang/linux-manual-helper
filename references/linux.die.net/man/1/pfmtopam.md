---
title: "pfmtopam(1): Convert PFM image to Netpbm format - Linux man page"
source: "https://linux.die.net/man/1/pfmtopam"
---

# pfmtopam(1) - Linux man page

## Name

pamtopfm - Convert PFM (Portable Float Map) image to Netpbm format

## Synopsis

**pfmtopam** [ **-maxval=** *n* ] [ **-verbose** ] [ *imagefile* ]

All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one. You may separate an option name and its value with white space instead of an equals sign.

## Description

This program is part of **Netpbm** (1).

**pfmtopam** reads a PFM (Portable Float Map) image and converts it to PAM.

See **[pamtopfm](https://linux.die.net/man/1/pamtopfm)** (1) **for** a **description** of PFM.

If you want one of the older, more portable Netpbm formats, run the output through **pamtopnm** .

**pamtopfm** creates a PAM with tuple type 'RGB' or 'GRAYSCALE' depending on whether or not the PFM is in the color subformat.

Use **[pamtopfm](https://linux.die.net/man/1/pamtopfm)** (1) **to** convert **a** PFM image to Netpbm format.

## Options

**-maxval=** *n*

: This specifies the maxval for the PAM. Default is 255.

**-verbose**
: This causes **pfmtopam** to display messages describing the PFM input file.

## See Also

**[pamtopfm](https://linux.die.net/man/1/pamtopfm)** (1), **pam** (1),

## History

**pfmtopam** was added to Netpbm in Release 10.22 (April 2004).

## Referenced By

**[pfm](https://linux.die.net/man/5/pfm)** (5)