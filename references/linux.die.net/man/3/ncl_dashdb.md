---
title: ncl_dashdb(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dashdb"
---

# ncl_dashdb(3) - Linux man page

## Name

DASHDB - Defines a dash pattern without labels.

## Synopsis

CALL DASHDB (IPAT)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_dashdb (int *ipat)

## Description

IPAT

(an input expression of type INTEGER) is a 16-bit dash pattern (1=solid, 0=blank); e.g., the binary number 1111000011110000, which is a decimal 61680, will give dashes of medium length.

## C-binding Description

The C-binding argument description is the same as the FORTRAN argument description.

## Examples

Use the ncargex command to see the following relevant examples: carline, colcon, cmpfil, cmpitm, cmplab, cmpmsk, cmptit, cmpusr, mpex08, tdashc, tdashl, tdashp, tdashs, fdldashd.

## Usage

DASHDB may be called to define a dash pattern for any of the four versions of Dashline.

A dash pattern defined by a call to DASHDB will supersede one defined by an earlier call to DASHDB or DASHDC.

## Access

To use DASHDB or c_dashdb, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: dashline, dashline_params, curved, dashdc, frstd, lastd, lined, reset, vectd, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial; NCAR Graphics Fundamentals, UNIX Version; User's Guide for NCAR GKS-0A Graphics

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.