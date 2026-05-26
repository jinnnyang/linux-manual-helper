---
title: ncl_gqchup(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gqchup"
---

# ncl_gqchup(3) - Linux man page

## Name

GQCHUP (Inquire character up vector) - retrieves the current value of the character up vector.

## Synopsis

CALL GQCHUP (ERRIND, CHUX, CHUY)

## C-binding Synopsis

#include <ncarg/gks.h>

void ginq_char_up_vec(Gint *err_ind, Gvec *char_up_vec);

## Description

ERRIND
: (Integer, Output) - If the inquired values cannot be returned correctly, a non-zero error indicator is returned in ERRIND, otherwise a zero is returned. Consult "User's Guide for NCAR GKS-0A Graphics" for a description of the meaning of the error indicators.

CHUX
: (Real, Output) - Gives the X world coordinate of a the up vector.

CHUY
: (Real, Output) - Gives the Y world coordinate of a the up vector.

## Usage

The up vector is that vector formed by the two coordinate points (0.,0.) and (CHUX,CHUY). See GSCHUP for more details on the meaning of the character up vector.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gtx, gstxp, gstxal, gstxfp, gschh, gschsp, gschup, gschxp, gscr, gstxci, gqtxp, gqtxal, gqtxfp, gqchh, gqchsp, gqchxp, plotchar, ginq_char_up_vec

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.