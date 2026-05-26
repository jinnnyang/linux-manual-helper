---
title: "ncl_gcrsg(3): creates GKS segment - Linux man page"
source: "https://linux.die.net/man/3/ncl_gcrsg"
---

# ncl_gcrsg(3) - Linux man page

## Name

GCRSG (Create segment) - creates a GKS segment.

## Synopsis

CALL GCRSG(SGNA)

## C-binding Synopsis

#include <ncarg/gks.h>

void gcreate_seg(Gint seg_name);

## Description

SGNA
: (Integer, Input) - Specifies the segment identifier that will be used in calls to subsequent segment functions applying to this segment. There can be a maximum of 100 segments in a given job step. Legal values for SGNA are integers between 0 and 99 inclusive.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gevtm, gactm, gclsg, gcsgwk, gdsg, gqopsg, gqsgus, gssgt., gcreate_seg

Hardcopy: "User's Guide for NCAR GKS-0A Graphics"

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.