---
title: dpmscapable(3) - Linux man page
source: "https://linux.die.net/man/3/dpmscapable"
---

# dpmscapable(3) - Linux man page

## Name

DPMSCapable - returns the DPMS capability of the X server

## Synopsis

```
cc  [  flag  ... ]  file  ... - lXext  [  library  ... ]
#include <X11/extensions/dpms.h>

 Bool DPMSCapable  ( Display * display  );
```

## Arguments

*display*

: Specifies the connection to the X server

## Description

The *DPMSCapable* function returns the Display Power Management Signaling (DPMS) capability of the X server, either TRUE (capable of DPMS) or FALSE (incapable of DPMS).

## Return Values

True

The *DPMSCapable* function returns True if the X server is capable of DPMS.

False

The *DPMSCapable* function returns True if the X server is incapable of DPMS.

## Referenced By

**[dpmsdisable](https://linux.die.net/man/3/dpmsdisable)** (3), **[dpmsenable](https://linux.die.net/man/3/dpmsenable)** (3), **[dpmsforcelevel](https://linux.die.net/man/3/dpmsforcelevel)** (3), **[dpmsgettimeouts](https://linux.die.net/man/3/dpmsgettimeouts)** (3), **[dpmsgetversion](https://linux.die.net/man/3/dpmsgetversion)** (3), **[dpmssettimeouts](https://linux.die.net/man/3/dpmssettimeouts)** (3)