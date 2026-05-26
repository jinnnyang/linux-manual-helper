---
title: ncl_ginq_max_norm_tran_num(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_ginq_max_norm_tran_num"
---

# ncl_ginq_max_norm_tran_num(3) - Linux man page

## Name

ginq_max_norm_tran_num (Inquire maximum normalization transformation number) - retrieves the maximum number of supported normalization transformations.

## Synopsis

#include <ncarg/gks.h>

void ginq_max_norm_tran_num(Gint *err_ind, Gint *max_norm_tran_num);

## Description

err_ind
: (Output) - If the inquired value cannot be returned correctly, a non-zero error indicator is returned in err_ind, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

max_norm_tran_num
: (Output) - Gives the maximum number of normalization transformations available in the GKS package. In NCAR GKS-0A, max_norm_tran_num = 2.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gsel_norm_tran** (3NCARG)*** **,** *****ginq_cur_norm_tran_num** (3NCARG)*** **,** *****ginq_norm_tran** (3NCARG)*** **,** *****getset** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.