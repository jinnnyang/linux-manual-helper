---
title: ncl_frstpt(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_frstpt"
---

# ncl_frstpt(3) - Linux man page

## Name

FRSTPT - generates a "pen-up" move to a specified point in the user coordinate system. FRSTPT is used in conjunction with the routine VECTOR to draw lines.

## Synopsis

CALL FRSTPT (PX,PY)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_frstpt (float px, float py)

## Description

PX

(an input expression of type REAL) defines the X user coordinate.

PY

(an input expression of type REAL) defines the Y user coordinate.

## C-BINDING DESCRIPTION ,,

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

Polyline type, line width, and color can be set by calling the GKS routines GSLN, GSLWSC, GSCR, and GSPLCI before calling FRSTPT.

Note that, for the sake of efficiency, the routines FRSTPT and VECTOR buffer the polylines resulting from pen moves. One must be sure to flush the SPPS polyline buffer before changing polyline attributes. A "CALL PLOTIF (0.,0.,2)" will flush the buffer.

## Examples

Use the ncargex command to see the following relevant examples: tgflas.

## Access

To use FRSTPT or c_frstpt, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: gpl, gsln, gslwsc, gscr, gsplci, spps, spps_params, vector, line, curve, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version; User's Guide for NCAR GKS-0A Graphics

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.