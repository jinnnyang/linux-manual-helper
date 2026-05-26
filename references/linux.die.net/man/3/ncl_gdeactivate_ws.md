---
title: "ncl_gdeactivate_ws(3): deactivates workstation - Linux man page"
source: "https://linux.die.net/man/3/ncl_gdeactivate_ws"
---

# ncl_gdeactivate_ws(3) - Linux man page

## Name

gdeactivate_ws (Deactivate workstation) - deactivates a workstation.

## Synopsis

#include <ncarg/gks.h>

void gdeactivate_ws(Gint ws_id);

## Description

ws_id
: (Input) - A number identifying the workstation to be deactivated. ws_id must be the same as that used in some previous gactivate_ws call.

## Usage

The specified workstation is removed from the set of active workstations. GKS output primitives are not sent to workstations that are not active.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gopen_gks** (3NCARG)*** **,** *****gopen_ws** (3NCARG)*** **,** *****gactivate_ws** (3NCARG)*** **,** *****gclose_ws** (3NCARG)*** **,** *****gclose_gks** (3NCARG)*** **,** *****opngks** (3NCARG)*** **,** *****clsgks** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.