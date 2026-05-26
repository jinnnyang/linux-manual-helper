---
title: "dpm_getifcevers(3): DPM client version number - Linux man page"
source: "https://linux.die.net/man/3/dpm_getifcevers"
---

# dpm_getifcevers(3) - Linux man page

## Name

dpm_getifcevers - get DPM client version number

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_getifcevers (char *** *version* **)**

## Description

**dpm_getifcevers** gets the DPM client version number.

## Options

*version*
: points at a buffer to receive the version number. The buffer must be at least 256 characters long.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *version* is a NULL pointer.