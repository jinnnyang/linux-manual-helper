---
title: "ncl_gclwk(3): closes workstation - Linux man page"
source: "https://linux.die.net/man/3/ncl_gclwk"
---

# ncl_gclwk(3) - Linux man page

## Name

GCLWK (Close workstation) - closes a workstation.

## Synopsis

CALL GCLWK (WKID)

## C-binding Synopsis

#include <ncarg/gks.h>

void gclose_ws(Gint ws_id);

## Description

WKID
: (Input, Integer) - A number identifying the workstation to be closed. WKID must be the same as that used in some previous GOPWK call.

## Usage

Close workstation updates the workstation and removes its identifier from the set of open workstations. The connection to the workstation is released and the associated connection ID is available for re-use.

## Access

To use GKS routines, load the NCAR GKS-0A library ncarg_gks.

## See Also

Online: gopks, gopwk, gacwk, gdawk, gclks, opngks, clsgks, gclear_ws

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.