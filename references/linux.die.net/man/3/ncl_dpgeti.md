---
title: ncl_dpgeti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dpgeti"
---

# ncl_dpgeti(3) - Linux man page

## Name

DPGETI - Retrieves the integral value of an internal parameter of type INTEGER or REAL.

## Synopsis

CALL DPGETI (PNAM,IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_dpgeti (char *pnam, int *ival)

## Description

PNAM

(an input constant or variable of type CHARACTER) specifies the name of the parameter to get. The name must appear as the first three characters of the string. Other characters may be used to document the use of the parameter being retrieved; for example, instead of just 'DPL', one can use 'DPL - DASH PATTERN LENGTH'.

IVAL

(an output variable of type INTEGER) is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved. If the internal parameter is a value "i" of type INTEGER, the value returned is "i". If the internal parameter is a value "r" of type REAL, the value returned is " **INT** (r)".

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to retrieve the current value of Dashpack parameters. For a complete list of parameters available in this utility, see the dashpack_params man page.

## Access

To use DPGETI or c_dpgeti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: dashpack, dashpack_params, dpcurv, dpdraw, dpfrst, dpgetc, dpgetr, dplast, dpline, dpsetc, dpseti, dpsetr, dpsmth, dpvect, ncarg_cbind.

Hardcopy: None.

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.