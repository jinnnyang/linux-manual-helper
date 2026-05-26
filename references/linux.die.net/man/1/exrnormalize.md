---
title: "exrnormalize(1): normalize OpenEXR image - Linux man page"
source: "https://linux.die.net/man/1/exrnormalize"
---

# exrnormalize(1) - Linux man page

## Name

exrnormalize - normalize an OpenEXR image

## Synopsis

**exrnormalize** input.exr output.exr [ *maxval* ]

## Description

Normalizes an OpenEXR file to [0,1] such that the brightest pixel in the image has one of its RGB components set to 1. If a maximum value is given on the command line, then that value is used instead of scanning the image.

## Authors

Billy Biggs <[vektor@dumbterm.net](mailto:vektor@dumbterm.net)>.

## See Also

***[exrtools](https://linux.die.net/man/1/exrtools)** (1)* .