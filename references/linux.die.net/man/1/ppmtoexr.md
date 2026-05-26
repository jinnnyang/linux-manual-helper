---
title: ppmtoexr(1) - Linux man page
source: "https://linux.die.net/man/1/ppmtoexr"
---

# ppmtoexr(1) - Linux man page

## Name

ppmtoexr - convert a PPM image to OpenEXR format

## Synopsis

**ppmtoexr** input.ppm output.exr

## Description

Converts a PPM file to an EXR file in [0,1]. If the input is 8 bit per channel, the input is gamma corrected according to the PPM standard. Images which are 16 bit per pixel are treated as linear intensity values.

This program works with the 48 bit per pixel PPM files output by the dcraw program for converting from raw pixel formats found on many digital cameras.

## Authors

Billy Biggs <[vektor@dumbterm.net](mailto:vektor@dumbterm.net)>.

## See Also

***[exrtools](https://linux.die.net/man/1/exrtools)** (1)* , ***[dcraw](https://linux.die.net/man/1/dcraw)** (1)* , ***[ppm](https://linux.die.net/man/5/ppm)** (5)* .