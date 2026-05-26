---
title: ncl_dpgetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dpgetr"
---

# ncl_dpgetr(3) - Linux man page

## Name

DPGETR - Retrieves the real value of an internal parameter of type REAL or INTEGER.

## Synopsis

CALL DPGETR (PNAM,RVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_dpgetr (char *pnam, float *rval)

## Description

PNAM

(an input expression of type CHARACTER) specifies the name of the parameter to get. The name must appear as the first three characters of the string. Other characters may be used to document the use of the parameter being retrieved; for example, instead of just 'LS1', one can use 'LS1 - LABEL SPACING PARAMETER 1'.

RVAL

(an output variable of type REAL) is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved. If the internal parameter is a value "r" of type REAL, the value returned is "r". If the internal parameter is a value "i" of type INTEGER, the value returned is " **REAL** (i)".

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current value of Dashpack parameters. For a complete list of parameters available in this utility, see the dashpack_params man page.

## Access

To use DPGETR or c_dpgetr, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the dashpack man page for a description of all Dashpack error messages and/or informational messages.

## See Also

Online: dashpack, dashpack_params, dpcurv, dpdraw, dpfrst, dpgetc, dpgeti, dplast, dpline, dpsetc, dpseti, dpsetr, dpsmth, dpvect, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.