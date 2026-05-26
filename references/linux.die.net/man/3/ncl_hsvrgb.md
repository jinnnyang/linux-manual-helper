---
title: ncl_hsvrgb(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_hsvrgb"
---

# ncl_hsvrgb(3) - Linux man page

## Name

HSVRGB - Converts a color specification given in the Hue, Saturation, and Value (HSV) color space to color values in the Red, Green, Blue (RGB) color space.

## Synopsis

CALL HSVRGB (H, S, V, R, G, B)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_hsvrgb (float h, float s, float v, float *r,  
float *g, float *b)

## Description

H

(REAL, input, range [0.,360.) ) represents the hue of the input color in HSV color space.

S

(REAL, input, range [0.,1.]) represents the saturation value of the input color in HSV color space. Saturation is a measure of how much white light is mixed with the color. Saturation values of 0. represent grays (with a gray value equal to the value V). Saturation values of 1. are fully saturated colors. The hue is undefined when S=0. The fully saturated pure hues occur when S=1. and V=1.

V

(REAL, input, range [0.,1.]) represents the value of the input color in HSV color space.

R

(REAL, output, range [0.,1.]) represents the red intensity component of the output color in RGB color space.

G

(REAL, output, range [0.,1.]) represents the green intensity component of the output color in RGB color space.

B

(REAL, output, range [0.,1.]) represents the blue intensity component of the output color in RGB color space.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Examples

Use the ncargex command to see the following relevant examples: coex03, tcolcv, fcce02.

## Access

To use HSVRGB or c_hsvrgb, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the colconv man page for a description of all Colconv error messages and/or informational messages.

## See Also

Online: colconv, hlsrgb, rgbhls, rgbhsv, rgbyiq, yiqrgb, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.