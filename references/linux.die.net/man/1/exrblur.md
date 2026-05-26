---
title: "exrblur(1): perform gaussian blur on OpenEXR - Linux man page"
source: "https://linux.die.net/man/1/exrblur"
---

# exrblur(1) - Linux man page

## Name

exrblur - perform a gaussian blur on an OpenEXR

image

## Synopsis

**exrblur** input.exr output.exr kernelsize

## Description

Performs a gaussian blur on the input image. This is useful for generating a whitepoint image for chromatic adaptation of locally adapting tone mapping algorithms.

The kernel size for the blur is given as a fraction of the image width. So, a kernelsize of 0.25 will perform a blur with a kernel width 1/4 of the image width.

## Authors

Billy Biggs <[vektor@dumbterm.net](mailto:vektor@dumbterm.net)>.

## See Also

***[exrtools](https://linux.die.net/man/1/exrtools)** (1)* .