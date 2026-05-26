---
title: ncl_opngks(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_opngks"
---

# ncl_opngks(3) - Linux man page

## Name

OPNGKS - Opens GKS, opens and activates an NCAR GCM workstation (workstation of type 1) with workstation ID of 1 and connection ID of 2.

## Status

OPNGKS is somewhat dated. It was primarily used with NCAR GKS-0A when this package only allowed for a single metacode workstation. Now that the NCAR GKS package provides for multiple workstations to be open, it is recommended that standard GKS calls to GOPKS, GOPWK, and GACWK be used instead.

## Synopsis

CALL OPNGKS

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_opngks()

## Examples

Use the ncargex command to see the following relevant examples: agex01.

## Access

To use OPNGKS or c_opngks, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: spps, gopks, gopwk, gacwk, clsgks, setusv, getusv, ncarg_cbind

Hardcopy: NCAR Graphics Fundamentals, UNIX Version; User's Guide for NCAR GKS-0A Graphics

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.