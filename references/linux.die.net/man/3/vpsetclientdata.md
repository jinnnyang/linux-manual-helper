---
title: "vpsetclientdata(3): define client data pointer - Linux man page"
source: "https://linux.die.net/man/3/vpsetclientdata"
---

# vpsetclientdata(3) - Linux man page

## Name

vpSetClientData - define a client data pointer

## Synopsis

#include <volpack.h>

vpResult

**vpSetClientData(** *vpc, client_data* **)**
: 
  vpContext * *vpc;*
  
  void * *client_data;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**
*client_data*
: Pointer to application-specific client data.

## Description

**vpSetClientData** is used to store a pointer to application-specific client data in the VolPack context. This pointer is passed to some of the callback routines (see **[vpsetcallback](https://linux.die.net/man/3/vpsetcallback)** (3)) to allow the application to define its own state variables. The pointer is not used by VolPack.

## Errors

The return value is always VP_OK.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3), **[vpsetcallback](https://linux.die.net/man/3/vpsetcallback)** (3)

## Referenced By

**[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)