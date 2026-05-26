---
title: gimpprint-resolutions(7) - Linux man page
source: "https://linux.die.net/man/7/gimpprint-resolutions"
---

# gimpprint-resolutions(7) - Linux man page

## Name

gimpprint-resolutions - Gimp-Print print resolutions

## Description

Gimp-Print supports many different resolutions, which are printer type specific. The option names are case sensitive. Not all resolutions are supported on all printers.

## Print Resolutons

**Epson Stylus printers**

Within each specified resolution, the quality is generally listed from worst to best (and generally higher quality means lower speed). For example, *360 DPI Unidirectional* is usually better than *360 DPI* . Characteristics of specific models and individual printers may affect the orderings to some degree; on many printers, with certain papers, unidirectional printing will improve quality substantially more than using an otherwise better quality printing mode.

The difference between different quality settings lies in the number of passes made over each line. "High" and "Highest" quality settings perform more passes, printing fewer dots with each pass over the same line and using different nozzles for each pass. This reduces banding effects, but requires more time.

*Interleave* modes use algorithms within the printer to generate the sequence of rows printed. These algorithms generally only work well at low printing resolutions. Many printers do not support this kind of printing at resolutions of 720 DPI and above, and some printers that do actually print just one row (using just one nozzle per color) at a time. While this particular use will produce extremely high quality (no banding whatsoever, normally), it is extremely slow and may eventually damage the print head due to ink pooling. All printers that we are aware of have no such trouble at 360 DPI.

We generally recommend the following resolutions for the following purposes:
: 
  The following resolutions are supported on printers other than the Stylus Pro (5000, 5500, 7000, 7500, 9000, 9500, and 10000) printers. Resolutions for those printers are listed in a later section. Please see the notes at the end of this section.
: 
  *
  
  This resolution is the default on all printers supporting this setting.
  
  1
  
  Works on printers that have a basic vertical spacing of 1/90". This includes the Stylus Color, Stylus Color 440, 460, 600, 640, 660, 670, and 1500, and Stylus Photo, Stylus Photo 700, 720, and EX.
  
  2
  
  Works on most printers that have a basic vertical spacing of 1/90, 1/180, or 1/360 inch. This includes Stylus Color, Stylus Color 440, 460, 600, 640, 660, 670, 800, 850, 900, 980, 1500, 1520, 3000, and Stylus Photo, Stylus Photo 700, 720 and EX.
  
  3
  
  Works on Stylus C70, C80, and C82; and Stylus Photo 950, 960, 2100, and 2200.
  
  4
  
  Works on older printers with dot spacing of 1/120 inch. This includes the Stylus Color Pro, Pro XL, 400, and 500.
  
  5
  
  Works on newer printers with dot spacing of 1/120 inch. This includes the Stylus C20, C40, C41, C42, C60, C61, and C62; the Stylus Color 480, 580, 680, 740, 760, 777, 860, 880, 83, and 1160, and the Stylus Photo 750, 780, 785, 790, 810, 820, 825, 830, 870, 875, 890, 895, 915, 925, 1270, 1280, 1290, and 2000P, and the Stylus Scan 2000 and 2500.
  
  6
  
  Works on all printers that do not support variable drop sizes. This includes the Stylus Color, Stylus Color 400, 440, 460, 500, 600, 640, 660, 800, 850, 1500, 1520, and 3000, Stylus Color Pro, Stylus Color Pro XL, and Stylus Photo, Stylus Photo 700, and EX.
  
  7
  
  Works on all printers that do support variable drop sizes. This includes all supported Epson Stylus printers except for those listed in note (6).
  
  8
  
  Recommended only on processors slower than 200 MHz, the system is heavily loaded with a faster processor, or if problems are experienced at 720x360.
  
  9
  
  Works on all supported printers except for Stylus Color, Stylus Color Pro, Stylus Color Pro XL, Stylus Color 1500, 1520, and 3000.
  
  10
  
  On printers that do not support variable drop size (see note (4)), this will print as fast as 360 DPI, and faster than 360 DPI High Quality. It will take twice as long to generate output, which may be important on a heavily loaded system or a processor slower than 200 MHz.
  
  11
  
  Works on some older printers, including the Stylus Color, Stylus Color 400, 500, 600, 800, 850, 1500, 1520, and 3000, Stylus Color Pro, and Stylus Color Pro XL. Not recommended except for the Stylus Color, Stylus Color 1500, 1520, and 3000.
  
  12
  
  Works on Stylus Color 600, 800, 850, 1520, and 3000. Not recommended unless other 1440x720 modes do not work.
  
  13
  
  Works on all printers that support 1440x720 DPI. This includes all supported printers except for the Stylus Color, Stylus Color Pro, Pro XL, 400, 440, 460, 480, 500, and 1500, and Stylus Photo. In addition, this may not work correctly on Stylus Color 1520 and Stylus Color 3000.
  
  14
  
  This is identical to 1440 x 720 Highest Quality (1440x720hq) on the Stylus Color 900.
  
  15
  
  Works on all printers that support 2880x720 DPI. This includes the Stylus C60, C61, C62, C70, C80, and C82, the Stylus Color 680, 777, 880, 83, and 980, and Stylus Photo 780, 790, 810, 820, 825, 830, 890, 915, 925, 950, 960, 1280, and 1290. This resolution is offered on the Stylus Photo 2100 and 2200, but may not work correctly.
  
  16
  
  Works on Epson Stylus Photo 825, 830, 925, 950, 960, 2100, 2200; Stylus C61, C62, C70, C80, C82 ; Stylus Pro 7600 and 9600. This resolution is not supported by Epson on the C70 and C80, but it works correctly on at least some such printers.
  
  17
  
  These resolutions print at particularly high speed on the Epson Stylus Photo 950, 960, 2100, and 2200 when printing in Four Color Standard or Three Color Composite modes, or when printing in monochrome or grayscale with any ink type other than Two Level Grayscale, Seven Color Photo, or Quadtone.
  The Stylus Pro printers (Stylus Pro 5000, 5500, 7000, 7500, 7600, 9000, 9500, 9600, and 10000) support additional interleave modes known as Full Overlap (FOL), Four Pass, and FOL2. The Stylus Pro 5500, 7500, 7600, 9500, 9600, and 10000 additionally have a mode called MW2. These modes can only be used at certain resolutions. Stylus Pro printers support the following resolutions:
  
  In addition, the Stylus Pro 7600 and 9600 printers support the following resolutions:
: 
  **PCL printers (including Hewlett-Packard and Lexmark 4076)**

In addition, the Stylus Pro 7600 and 9600 printers support the following resolutions:
: 
  Note: the higher resolutions of newer PCL printers using "Photo-Ret" are not yet supported.
  
  **Lexmark printers (other than the 4076)**
: 
  **Canon printers**

1200 DPI printers (BJC 7000, BJC 7100, BJC 8500):
: 1440 DPI printers (BJC 30, BJC 50, BJC 55, BJC 80, BJC 85, BJC 210, BJC 240, BJC 250, BJC 1000, BJC 2000, BJC 3000, BJC 4300, BJC 4400, BJC 6000, BJC 6100, BJC 6200, BJC 6500, BJC 8200, S400, S450, S800, S4500):
: 
  ## Copyright
  
  Copyright © 2001 Michael Sweet ([mike@easysw.com](mailto:mike@easysw.com)) and Robert Krawitz ([rlk@alum.mit.edu](mailto:rlk@alum.mit.edu))
  
  This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
  
  This manual page was written by Roger Leigh ([roger@whinlatter.uklinux.net](mailto:roger@whinlatter.uklinux.net))

## See Also

**[gimpprint-color](https://linux.die.net/man/7/gimpprint-color)** (7), **[gimpprint-dithers](https://linux.die.net/man/7/gimpprint-dithers)** (7), **[gimpprint-imagetypes](https://linux.die.net/man/7/gimpprint-imagetypes)** (7), **[gimpprint-inktypes](https://linux.die.net/man/7/gimpprint-inktypes)** (7), **[gimpprint-mediasizes](https://linux.die.net/man/7/gimpprint-mediasizes)** (7), **[gimpprint-mediasources](https://linux.die.net/man/7/gimpprint-mediasources)** (7), **[gimpprint-mediatypes](https://linux.die.net/man/7/gimpprint-mediatypes)** (7), **[gimpprint-models](https://linux.die.net/man/7/gimpprint-models)** (7).

## Referenced By

**[gimpprint](https://linux.die.net/man/3/gimpprint)** (3), **[ijsgimpprint](https://linux.die.net/man/1/ijsgimpprint)** (1)