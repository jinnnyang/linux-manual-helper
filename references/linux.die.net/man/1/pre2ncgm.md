---
title: pre2ncgm(1) - Linux man page
source: "https://linux.die.net/man/1/pre2ncgm"
---

# pre2ncgm(1) - Linux man page

## Name

pre2ncgm - convert a pre-CGM NCAR metafile to an NCAR CGM.

## Synopsis

**pre2ncgm** [ **-n** ]

## Description

The "pre2ncgm" command reads a pre-CGM NCAR metafile from standard input and writes an NCAR CGM file to standard output. When plotted, the output file should have virtually the same appearance as the input file.

## Options

**-n**

When this option appears, all text and header records which appear in the input file (created by PRSIM) are not copied to the output file.

## Examples

The command

: **pre2ncgm** < input-file > output-file

causes "input-file" (which should be a pre-CGM NCAR metafile) to be read and the equivalent NCAR CGM file to be written to "output-file").

## Diagnostics

Various errors are detected by "pre2ncgm" and are written to /dev/tty.

## Files

/usr/local/bin/pre2ncgm.run

## Version

1.00 (1-Aug-90)

## See Also

**ctrans** (1NCARG)

## Copyright

Copyright © 1987-2002  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.