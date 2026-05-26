---
title: ncl_arseti(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_arseti"
---

# ncl_arseti(3) - Linux man page

## Name

ARSETI - Provides a new integer value for an Areas parameter.

## Synopsis

CALL ARSETI (PNAM,IVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_arseti (char *pnam, int ival)

## Description

PNAM

(an input constant or variable of type CHARACTER) - The name of the parameter that you want to set. The character string can be of any length, but only the first two characters of it will be examined.

IVAL

(an input expression of type INTEGER) - The integer value you select for the parameter. If the parameter is of type INTEGER, it will be given the value IVAL; if is is of type REAL, it will be given the value REAL(IVAL).

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Areas parameters. For a complete list of parameters available in this utility, see the areas_params man page.

## Examples

Use the ncargex command to see the following relevant examples: cardb1, arex01.

## Access

To use ARSETI or c_arseti, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## Messages

See the areas man page for a description of all Areas error messages and/or informational messages.

## See Also

Online: areas, areas_params, ardbpa, ardrln, aredam, argeti, argetr, argtai, arinam, armvam, arpram, arscam, arsetr, ncarg_cbind

Hardcopy: NCAR Graphics Contouring and Mapping Tutorial

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.