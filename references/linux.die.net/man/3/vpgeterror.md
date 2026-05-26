---
title: "vpgeterror(3): error codes - Linux man page"
source: "https://linux.die.net/man/3/vpgeterror"
---

# vpgeterror(3) - Linux man page

## Name

vpGetError, vpGetErrorString - retrieve error codes

## Synopsis

#include <volpack.h>

vpResult

**vpGetError(** *vpc* **)**
: vpContext * *vpc;*

char *
**vpGetErrorString(** *code* **)**
: vpResult *code;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

*code*

A VolPack error result code.

## Description

These routines are used for error handling. **vpGetError** return the error code from the first function call that failed since the last call to **vpGetError** . **vpGetErrorString** returns a descriptive string corresponding to an error code. The string is stored in a global array so it does not need to be copied to separate memory.

## Errors

**vpGetError** cannot fail. A return value not equal to VP_OK means that some previous function call has failed. **vpGetErrorString** returns NULL if *code* **is invalid.**

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3)