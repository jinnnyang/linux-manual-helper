---
title: ncl_gqcntn(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqcntn"
---

# ncl_gqcntn(3) - Linux man page

## Name

GQCNTN (Inquire current normalization transformation number) - retrieves the number of the current normalization transformation.

## Synopsis

CALL GQCNTN (ERRIND, CTNR)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_cur_norm_tran_num(Gint *err_ind, Gint *norm_tran_num);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

CTNR
: (Integer, Output) - Returns the current normalization transformation number as set by default or by a call to GSELNT.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gselnt, gqmntn, gqnt, getset, ginq_cur_norm_tran_num

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.