---
title: "fcaps(1): report available fontcaps - Linux man page"
source: "https://linux.die.net/man/1/fcaps"
---

# fcaps(1) - Linux man page

## Name

fcaps - report available fontcaps

## Synopsis

**fcaps** [ **-V** ]

## Description

**fcaps** is a simple script that reports all the available fontcaps for use in metafile translation by the metafile translator *****ctrans** (1NCARG)*** .

## Options

**-V**
: Print the version number and then exit.

## Environment

**NCARG_ROOT**
: Path to root of NCAR Graphics installation.

**NCARG_LIB**
: If set this variable contains the path to the installed NCAR Graphics libraries. **NCARG_LIB** overrides **NCARG_ROOT** .

## Files

$NCARG_ROOT/lib/ncarg/fontcaps/*
: The fontcaps.

$NCARG_LIB/ncarg/fontcaps/*
: The fontcaps.

## See Also

*****gcaps** (5NCARG)*** **,** *****ctrans** (1NCARG)*** **,** *****ictrans** (1NCARG)*** **,** *****fontcap** (5NCARG)***

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.