---
title: ncl_cpgetc(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_cpgetc"
---

# ncl_cpgetc(3) - Linux man page

## Name

CPGETC - Retrieves the current value of an internal parameter of type CHARACTER.

## Synopsis

CALL CPGETC (PNAM, CVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_cpgetc (char *pnam, char *cval, int len)

## Description

PNAM

(CHARACTER, input) is the name of a parameter whose character value is to be retrieved. Only the first three characters of PNAM are examined. It is recommended that the rest of the character string be used to improve the readability of the code. For example, instead of just 'LLT', use 'LLT - LINE LABEL TEXT'.

CVAL

(CHARACTER, output) is a variable in which the value of the parameter specified by PNAM is to be returned.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions with the following exception:

len

The size of cval as dimensioned in the calling program.

## Usage

This routine allows you to retrieve the current value of Conpack parameters. For a complete list of parameters available in this utility, see the conpack_params man page.

## Examples

Use the ncargex command to see the following relevant example: cpex07.

## Access

To use CPGETC or c_cpgetc, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the conpack man page for a description of all Conpack error messages and/or informational messages.

## See Also

Online: conpack, conpack_params, cpback, cpchcf, cpchcl, cpchhl, cpchil, cpchll, cpcica, cpclam, cpcldm, cpcldr, cpcltr, cpcnrc, cpdrpl, cpezct, cpgeti, cpgetr, cplbam, cplbdr, cpmpxy, cpmviw, cpmvrw, cppkcl, cppklb, cprect, cprset, cpscae, cpsetc, cpseti, cpsetr, cpsps1, cpsps2, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.