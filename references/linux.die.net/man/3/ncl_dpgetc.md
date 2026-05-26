---
title: ncl_dpgetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_dpgetc"
---

# ncl_dpgetc(3) - Linux man page

## Name

DPGETC - Retrieves the current character value of an internal parameter.

## Synopsis

CALL DPGETC (PNAM,CVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_dpgetc (char *pnam, char *cval, int len)

## Description

PNAM

(an input constant or variable of type CHARACTER) specifies the name of the parameter to get. The name must appear as the first three characters of the string. Other characters may be used to document the use of the parameter being retrieved; for example, instead of just 'CRB', one can use 'CRB - CHARACTER REPRESENTING BREAK'.

CVAL

(an output variable of type CHARACTER) is the name of the variable into which the value of the internal parameter specified by PNAM is to be retrieved.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions with the following exception:

len

The size of cval as dimensioned in the calling program.

## Usage

This routine allows you to retrieve the current value of Dashpack parameters. For a complete list of parameters available in this utility, see the dashpack_params man page.

## Access

To use DPGETC or c_dpgetc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the dashpack man page for a description of all Dashpack error messages and/or informational messages.

## See Also

Online: dashpack, dashpack_params, dpcurv, dpdraw, dpfrst, dpgeti, dpgetr, dplast, dpline, dpsetc, dpseti, dpsetr, dpsmth, dpvect, ncarg_cbind.

Hardcopy: None.

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.