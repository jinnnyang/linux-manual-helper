---
title: gshhstograss(1) - Linux man page
source: "https://linux.die.net/man/1/gshhstograss"
---

# gshhstograss(1) - Linux man page

## Name

gshhs2grass - Extracting GSHHS and WDBII data in GRASS-compatible ASCII format

## Synopsis

**gshhs2grass -i** gshhs_[f|h|i|l|c].b [ **-x** *minx* ] [ **-X** *maxx* ] [ **-y** *miny* ] [ **-Y** *maxy* ]

## Description

**gshhs2grass** reads the binary coastline (GSHHS) and and translates it into an ASCII format suitable for import into GRASS. It automatically handles byte-swabbing between different architectures.

*gshhs_[f|h|i|l|c].b*
: One of the GSHHS binary data file as distributed with the GSHHS data supplement. Any of the 5 standard resolutions (full, high, intermediate, low, crude) can be used. The resulting files are called dig_[ascii|att|cats].gshhs_[f|h|i|l|c].

## Options

**-x**
: Specify a minimum (west) longitude.

**-X**
: Specify a maximum (east) longitude.

**-y**
: Specify a minimum (south) latitude.

**-Y**
: Specify a maximum (north) latitude.

## Examples

To convert the full GSHHS data set , try

**gshhs2grass** *gshhs_f.b*

## Bugs

Not updated to handle the WDBII line data (borders or rivers).

## Author

Original version by Simon Cox ([simon@ned.dem.csiro.au](mailto:simon@ned.dem.csiro.au)) with some maintenance by Paul Wessel ([pwessel@hawaii.edu](mailto:pwessel@hawaii.edu)).

## See Also

***[gmt](https://linux.die.net/man/1/gmt)** (1)* , ***[gshhs](https://linux.die.net/man/1/gshhs)** (1) **[gshhs_dp](https://linux.die.net/man/1/gshhs_dp)** (1)*