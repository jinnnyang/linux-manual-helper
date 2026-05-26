---
title: ncl_gsmk(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gsmk"
---

# ncl_gsmk(3) - Linux man page

## Name

GSMK (Set marker type) - sets the type of polymarker to be used in subsequent GPM calls.

## Synopsis

CALL GSMK (MTYPE)

## C-binding Synopsis

#include <ncarg/gks.h>

void gset_marker_type(Gint marker_type);

## Description

MTYPE
: (Integer, Input) - Selects the type of marker to be drawn. Options are:

< 0
: implementation dependent (not used in NCAR GKS-0A)

1
: . (dot)

2
: + (plus)

3
: * (asterisk) This is the default

4
: o (circle)

5
: X (cross)

>= 6
: reserved for registration or future standardization

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gpm, gsmksc, gscr, gspmci, gqmk, gqmksc, gqpmci, point, points, ngdots, gset_marker_type

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.