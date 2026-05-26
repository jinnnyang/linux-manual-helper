---
title: exricamtm(1) - Linux man page
source: "https://linux.die.net/man/1/exricamtm"
---

# exricamtm(1) - Linux man page

## Name

exricamtm - performs tone mapping on an OpenEXR image (iCAM)

## Synopsis

**exricamtm** input.exr blur.exr output.exr

## Description

Performs the non-linear response compression portion of the iCAM tone mapping algorithm described in this paper:

G.M. Johnson and M.D. Fairchild. *Rendering* HDR Images. IS&T/SID 11th Color Imaging Conference. 36-41 (2003)

The input image should be normalized, and the whitepoint image should be at the same scale factor as the input image. The output image should be normalized before viewing.

## Authors

Billy Biggs <[vektor@dumbterm.net](mailto:vektor@dumbterm.net)>.

## See Also

***[exrtools](https://linux.die.net/man/1/exrtools)** (1)* .