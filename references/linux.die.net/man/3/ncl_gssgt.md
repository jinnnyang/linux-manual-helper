---
title: ncl_gssgt(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gssgt"
---

# ncl_gssgt(3) - Linux man page

## Name

GSSGT (Set segment transformation) - Associates a segment transformation with a named segment.

## Synopsis

CALL GSSGT(SGNA,M)

## C-binding Synopsis

#include <ncarg/gks.h>

void gset_seg_tran(Gint seg_name, const Gtran_matrix tran_matrix);

## Description

SGNA
: (Integer, Input) - A segment name as used in a previous GCRSG call.

M
: (Real, Input) - A 2x3 array giving the GKS segment transformation to be associated with the segment specified in SGNA.

## Usage

When the segment named in SGNA is displayed, the coordinates of its primitives are transformed by the matrix specified in M.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gactm, gevtm, gclsg, gcrsg, gcsgwk, gdsg, gqopsg, gqsgus., gset_seg_tran

Hardcopy: "User's Guide for NCAR GKS-0A Graphics"

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.