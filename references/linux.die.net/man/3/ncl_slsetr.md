---
title: ncl_slsetr(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_slsetr"
---

# ncl_slsetr(3) - Linux man page

## Name

SLSETR - Provides a new real value for an internal parameter of Scrolled_title of type INTEGER or REAL. See the scrolled_title_params man page for a complete list of all the Scrolled_title internal parameters.

## Synopsis

CALL SLSETR (PNAM, RVAL)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_slsetr (char *pnam, float rval)

## Description

PNAM

(an input constant or variable of type CHARACTER) specifies the name of the parameter to be set. Only the first three characters of the string are examined.

RVAL

(an input expression of type REAL) is the desired value of the internal parameter. If the internal parameter is of type INTEGER, it will be given the value INT(RVAL). If the internal parameter is of type REAL, it will be given the value RVAL.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Usage

This routine allows you to set the current value of Scrolled_title parameters. For a complete list of parameters available in this utility, see the scrolled_title_params man page.

## Examples

Use the ncargex command to see the following relevant example: slex01.

## Access

To use SLSETR or c_slsetr, load the NCAR Graphics libraries ncarg, ncarg_gks, ncarg_c, and ncarg_c, preferably in that order.

## Messages

See the scrolled_title man page for a description of all Scrolled_title error messages and/or informational messages.

## See Also

Online: ftitle, scrolled_title, scrolled_title_params, slgeti, slgetr, slogap, slrset, slseti, stitle, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version; User's Guide for NCAR GKS-0A Graphics

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.