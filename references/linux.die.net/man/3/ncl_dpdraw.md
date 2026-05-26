---
title: ncl_dpdraw(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dpdraw"
---

# ncl_dpdraw(3) - Linux man page

## Name

DPDRAW - Used to draw a curve when fractional coordinates are available and no smoothing is to be done.

## Synopsis

CALL DPDRAW (XCPF,YCPF,IFVL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_dpdraw (float xcpf, float ycpf, int ifvl);

## Description

XCPF

(an input expression of type REAL) specifies the X coordinate of a point in the fractional coordinate system. Ignored when IFVL = 2.

YCPF

(an input expression of type REAL) specifies the Y coordinate of a point in the fractional coordinate system. Ignored when IFVL = 2.

IFVL

(an input expression of type INTEGER) indicates what type of call is being done: "0" implies a "first-point" call, "1" implies a "vector" call, and "2" implies a "last-point" or "buffer-flush" call.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

Use "CALL DPDRAW(XCPF,YCPF,0)" to do a "pen-up" move to the first point in a sequence of points defining a curve.

Use "CALL DPDRAW(XCPF,YCPF,1)" to do "pen-down" moves to the second and following points in a sequence of points defining a curve.

Use "CALL DPDRAW(0.,0.,2) to terminate a sequence of calls, finish drawing the curve, and flush internal buffers.

## Examples

Use the ncargex command to see the following relevant examples: tdshpk.

## Access

To use DPDRAW or c_dpdraw, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: dashpack, dashpack_params, dpcurv, dpfrst, dpgetc, dpgeti, dpgetr, dplast, dpline, dpsetc, dpseti, dpsetr, dpsmth, dpvect, ncarg_cbind.

Hardcopy: None.

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.