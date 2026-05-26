---
title: exrchr(1) - Linux man page
source: "https://linux.die.net/man/1/exrchr"
---

# exrchr(1) - Linux man page

## Name

exrchr - apply chromatic adaptation to an OpenEXR

image

## Synopsis

**exrchr** input.exr blur.exr output.exr degree_of_adaptation

## Description

Applies chromatic adaptation on the given input file using a per-pixel whitepoint from the file blur.exr. The degree of adaptation is specified on the command line, and should be in the range [0,1] where 1 means fully adapted to the white point.

Chromatic adaptation is performed using the space and transform from the CIECAM02 colour appearance model.

## Authors

Billy Biggs <[vektor@dumbterm.net](mailto:vektor@dumbterm.net)>.

## See Also

***[exrtools](https://linux.die.net/man/1/exrtools)** (1)* .