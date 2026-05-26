---
title: pbmmake(1) - Linux man page
source: "https://linux.die.net/man/1/pbmmake"
---

# pbmmake(1) - Linux man page

## Name

pbmmake - create a blank bitmap of a specified size

## Synopsis

**pbmmake** [ **-white** | **-black** | **-gray** ] *width height*

You can abbreviate any option to its shortest unique prefix.

## Description

This program is part of **Netpbm** (1).

**pbmmake** produces a PBM image of the specified width and height, either all black, all white, or a dithered gray. The default is white.

## Options

In addition to the usual **-white** and **-black** , this program implements **-gray** . This gives a simple 50% gray pattern with 1's and 0's alternating.

## See Also

**[pgmmake](https://linux.die.net/man/1/pgmmake)** (1), **[ppmmake](https://linux.die.net/man/1/ppmmake)** (1), **pbm** (1)

## Author

Copyright © 1989 by Jef Poskanzer.

## Referenced By

**[pnmpad](https://linux.die.net/man/1/pnmpad)** (1)