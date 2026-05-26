---
title: "gcaps(1): report available graphcaps - Linux man page"
source: "https://linux.die.net/man/1/gcaps"
---

# gcaps(1) - Linux man page

## Name

gcaps - report available graphcaps

## Synopsis

**gcaps** [ **-V** ]

## Description

**gcaps** is a simple script that reports all the available graphcaps for use in metafile translation by the metafile translator *****ctrans** (1NCARG)*** .

## Options

**-V**
: Print the version number and then exit.

## Environment

**NCARG_ROOT**
: Path to root of NCAR Graphics installation.

**NCARG_LIB**
: If set this variable contains the path to the installed NCAR Graphics libraries. **NCARG_LIB** overrides **NCARG_ROOT** .

## Files

$NCARG_ROOT/lib/ncarg/graphcaps/*
: The graphcaps.

$NCARG_LIB/ncarg/graphcaps/*
: The graphcaps.

## See Also

*****fcaps** (1NCARG)*** **,** *****ctrans** (1NCARG)*** **,** *****ictrans** (1NCARG)*** **,** *****graphcap** (5NCARG)***

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.