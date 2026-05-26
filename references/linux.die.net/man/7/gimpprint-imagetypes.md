---
title: "gimpprint-imagetypes(7): Gimp-Print image types - Linux man page"
source: "https://linux.die.net/man/7/gimpprint-imagetypes"
---

# gimpprint-imagetypes(7) - Linux man page

## Name

gimpprint-imagetypes - Gimp-Print image types

## Description

Gimp-Print includes several image types which can be used to optimise the dither, depending on the type of image you wish to print.

## Image Type

Possible values are:

: 
  Option *0* is the fastest. It generates strong, but not particularly accurate, colors. There may be some fairly sharp color transitions in this mode.
  
  Option *1* generates more accurate colors, but is slower.
  
  Option *2* generates the most accurate colors, but is considerably slower.
  
  Note that any of the modes may be used with either color or black & white output. If black and white output is requested, but a color mode used, composite color will be printed. This generally offers smoother tone, but less purity of gray or black, than pure black ink. Furthermore, it is possible to tune the color of the gray (to achieve warmer or cooler effects) using the color controls in this fashion.
  
  ## Copyright
  
  Copyright © 2001 Michael Sweet ([mike@easysw.com](mailto:mike@easysw.com)) and Robert Krawitz ([rlk@alum.mit.edu](mailto:rlk@alum.mit.edu))
  
  This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
  
  This manual page was written by Roger Leigh ([roger@whinlatter.uklinux.net](mailto:roger@whinlatter.uklinux.net))

## See Also

**[gimpprint-color](https://linux.die.net/man/7/gimpprint-color)** (7), **[gimpprint-dithers](https://linux.die.net/man/7/gimpprint-dithers)** (7), **[gimpprint-inktypes](https://linux.die.net/man/7/gimpprint-inktypes)** (7), **[gimpprint-mediasizes](https://linux.die.net/man/7/gimpprint-mediasizes)** (7), **[gimpprint-mediasources](https://linux.die.net/man/7/gimpprint-mediasources)** (7), **[gimpprint-mediatypes](https://linux.die.net/man/7/gimpprint-mediatypes)** (7), **[gimpprint-models](https://linux.die.net/man/7/gimpprint-models)** (7), **[gimpprint-resolutions](https://linux.die.net/man/7/gimpprint-resolutions)** (7).

## Referenced By

**[gimpprint](https://linux.die.net/man/3/gimpprint)** (3)