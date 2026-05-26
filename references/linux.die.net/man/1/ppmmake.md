---
title: ppmmake(1) - Linux man page
source: "https://linux.die.net/man/1/ppmmake"
---

# ppmmake(1) - Linux man page

## Name

ppmmake - create a PPM image of a specified color and dimensions

## Synopsis

**ppmmake** [ **-maxval=** *maxval* ] *color width height*

All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or an equals sign between an option name and its value.

## Description

This program is part of **Netpbm** (1).

**ppmmake** produces a PPM image of the specified color, width, height, and maxval.

Specify the color ( *color* ) as described for the argument of the **ppm_parsecolor()** library routine .

## Examples

```
ppmmake red 50 50

ppmmake rgb:ff/80/80 50 100 -maxval=5
```

## Options

**-maxval=** *maxval*

: 
  The maxval for the generated image. Default is 255.
  
  This option did not exist before June 2002. Before, the maxval was always 255.

## See Also

**[pbmmake](https://linux.die.net/man/1/pbmmake)** (1), **[pgmmake](https://linux.die.net/man/1/pgmmake)** (1), **[ppmpat](https://linux.die.net/man/1/ppmpat)** (1), **ppm** (1)

## Author

Copyright © 1991 by Jef Poskanzer.

## Referenced By

**[fig2dev](https://linux.die.net/man/1/fig2dev)** (1), **[pamgradient](https://linux.die.net/man/1/pamgradient)** (1), **[pamlookup](https://linux.die.net/man/1/pamlookup)** (1), **[pamtouil](https://linux.die.net/man/1/pamtouil)** (1), **[pnmcolormap](https://linux.die.net/man/1/pnmcolormap)** (1), **[ppmlabel](https://linux.die.net/man/1/ppmlabel)** (1), **[ppmrainbow](https://linux.die.net/man/1/ppmrainbow)** (1), **[ppmrough](https://linux.die.net/man/1/ppmrough)** (1), **[webcollage](https://linux.die.net/man/6/webcollage)** (6)