---
title: pgmmake(1) - Linux man page
source: "https://linux.die.net/man/1/pgmmake"
---

# pgmmake(1) - Linux man page

## Name

pgmmake - create a PGM image of a specified gray level and dimensions

## Synopsis

**pgmmake** [ **-maxval=** *maxval* ] *graylevel width height*

All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or an equals sign between an option name and its value.

## Description

This program is part of **Netpbm** (1).

**pgmmake** produces a PGM image of the specified gray level, width, height, and maxval.

Specify the gray level ( *graylevel* ) as a decimal floating point number in the range [0, 1]. E.g. 1 is white, 0 is black, and 0.5 is half luminosity gray.

## Examples

```
pgmmake 1 50 50

pgmmake .2 50 100 -maxval=5
```

## Options

**-maxval=** *maxval*

: The maxval for the generated image. Default is 255.

## See Also

**[pbmmake](https://linux.die.net/man/1/pbmmake)** (1), **[ppmmake](https://linux.die.net/man/1/ppmmake)** (1), **pgm** (1)

## History

This program was new in Netpbm 10.32 (February 2006).

With older Netpbm, use **ppmmake** and **ppmtopgm** .