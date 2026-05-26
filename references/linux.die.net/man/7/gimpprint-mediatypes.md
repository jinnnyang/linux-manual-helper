---
title: "gimpprint-mediatypes(7): Gimp-Print media types - Linux man page"
source: "https://linux.die.net/man/7/gimpprint-mediatypes"
---

# gimpprint-mediatypes(7) - Linux man page

## Name

gimpprint-mediatypes - Gimp-Print media types

## Description

Gimp-Print supports many different media types, which are printer type specific. The option names are case sensitive. Two names are listed for each resolution; the first (short) name is the *mediatype* , and the second (long) name is descriptive. Not all media types are supported on all printers.

## Media Types

**Epson and Lexmark (other than the 4076) inkjet printers**

: 
  We have found that glossy photo papers not specifically designed for Epson printers generally perform poorly in Epson printers. The ink tends to pool on the paper, causing muddy shadows and possibly leaving ink on the printer rollers. Use of the highest quality printing modes (1440x720 highest quality and 2880x720 unidirectional) produces the best result on such papers, probably because printing is slower and there is more time for the ink to dry.
  
  **Canon printers**
: 
  **PCL (Hewlett-Packard and Lexmark 4076) inkjet printers**

PCL laser printers do not allow specification of any media type.

## Copyright

Copyright © 2001 Michael Sweet ([mike@easysw.com](mailto:mike@easysw.com)) and Robert Krawitz ([rlk@alum.mit.edu](mailto:rlk@alum.mit.edu))

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This manual page was written by Roger Leigh ([roger@whinlatter.uklinux.net](mailto:roger@whinlatter.uklinux.net))

## See Also

**[gimpprint-color](https://linux.die.net/man/7/gimpprint-color)** (7), **[gimpprint-dithers](https://linux.die.net/man/7/gimpprint-dithers)** (7), **[gimpprint-imagetypes](https://linux.die.net/man/7/gimpprint-imagetypes)** (7), **[gimpprint-inktypes](https://linux.die.net/man/7/gimpprint-inktypes)** (7), **[gimpprint-mediasizes](https://linux.die.net/man/7/gimpprint-mediasizes)** (7), **[gimpprint-mediasources](https://linux.die.net/man/7/gimpprint-mediasources)** (7), **[gimpprint-models](https://linux.die.net/man/7/gimpprint-models)** (7), **[gimpprint-resolutions](https://linux.die.net/man/7/gimpprint-resolutions)** (7).

## Referenced By

**[gimpprint](https://linux.die.net/man/3/gimpprint)** (3), **[ijsgimpprint](https://linux.die.net/man/1/ijsgimpprint)** (1)