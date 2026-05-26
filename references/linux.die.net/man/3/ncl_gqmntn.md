---
title: ncl_gqmntn(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqmntn"
---

# ncl_gqmntn(3) - Linux man page

## Name

GQMNTN (Inquire maximum normalization transformation number) - retrieves the maximum number of supported normalization transformations.

## Synopsis

CALL GQMNTN (ERRIND, MAXTRN)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_max_norm_tran_num(Gint *err_ind, Gint *max_norm_tran_num);

## Description

ERRIND
: (Integer, Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

MAXTRN
: (Integer, Output) - Gives the maximum number of normalization transformations available in the GKS package. In NCAR GKS-0A, MAXTRN = 2.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gselnt, gqcntn, gqnt, getset, ginq_max_norm_tran_num

Hardcopy: "User's Guide for NCAR GKS-0A Graphics"

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.