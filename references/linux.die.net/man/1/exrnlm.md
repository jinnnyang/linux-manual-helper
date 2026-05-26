---
title: exrnlm(1) - Linux man page
source: "https://linux.die.net/man/1/exrnlm"
---

# exrnlm(1) - Linux man page

## Name

exrnlm - perform non-linear masking correction

on an OpenEXR image

## Synopsis

**exrnlm** input.exr blur.exr output.exr

## Description

Performs the non-linear masking function described in this paper:

N. Moroney. *Local* Color Correction Using Non-Linear Masking. IS&T 8th Color Imaging Conference, 108-111 (2000).

The input image should be normalized, and the whitepoint image should be at the same scale factor as the input image.

## Authors

Billy Biggs <[vektor@dumbterm.net](mailto:vektor@dumbterm.net)>.

## See Also

***[exrtools](https://linux.die.net/man/1/exrtools)** (1)* .