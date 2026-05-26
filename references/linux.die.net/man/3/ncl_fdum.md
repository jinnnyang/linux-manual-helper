---
title: ncl_fdum(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_fdum"
---

# ncl_fdum(3) - Linux man page

## Name

FDUM - A routine called when fatal errors occur.

## Synopsis

CALL FDUM

## Description

This routine is not intended to be called by the user. It is called by SETER when a fatal error is being processed and a STOP is about to be executed. The default version of FDUM does nothing. A user-supplied replacement version may take some other (system-dependent or program-dependent) action which would be helpful in diagnosing what may have caused the error to occur.

FDUM has no arguments.

## Examples

Use the ncargex command to see the following relevant examples: tseter, arex02.

## Access

To use FDUM, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: entsr, eprin, errof, error_handling, icfell, icloem, nerro, retsr, semess, seter, ncarg_cbind

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.