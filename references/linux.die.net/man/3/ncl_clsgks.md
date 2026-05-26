---
title: ncl_clsgks(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_clsgks"
---

# ncl_clsgks(3) - Linux man page

## Name

CLSGKS - Deactivates workstation 1, closes workstation 1, and closes GKS.

## Status

CLSGKS is somewhat dated. It was primarily used with NCAR GKS-0A when this package only allowed for a single metacode workstation. Now that the NCAR GKS package provides for multiple workstations to be open, it is recommended that standard GKS calls to GDAWK, GCLWK, and GCLKS be used instead.

## Synopsis

CALL CLSGKS

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_clsgks()

## Examples

Use the ncargex command to see the following relevant examples: agex01.

## Access

To use CLSGKS or c_clsgks, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: spps, gdawk, gclwk, gclks, opngks, setusv, getusv, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version; User's Guide for NCAR GKS-0A Graphics

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.