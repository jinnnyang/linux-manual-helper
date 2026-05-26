---
title: "ncl_gclose_ws(3): closes workstation - Linux man page"
source: "https://linux.die.net/man/3/ncl_gclose_ws"
---

# ncl_gclose_ws(3) - Linux man page

## Name

gclose_ws (Close workstation) - closes a workstation.

## Synopsis

#include <ncarg/gks.h>

void gclose_ws(Gint ws_id);

## Description

ws_id
: (Input) - A number identifying the workstation to be closed. ws_id must be the same as that used in some previous gopen_ws call.

## Usage

Close workstation updates the workstation and removes its identifier from the set of open workstations. The connection to the workstation is released and the associated connection ID is available for re-use.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gopen_gks** (3NCARG)*** **,** *****gopen_ws** (3NCARG)*** **,** *****gactivate_ws** (3NCARG)*** **,** *****gdeactivate_ws** (3NCARG)*** **,** *****gclose_gks** (3NCARG)*** **,** *****opngks** (3NCARG)*** **,** *****clsgks** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.