---
title: tspi_context_connect(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_connect"
---

# tspi_context_connect(3) - Linux man page

## NAME.

Tspi_Context_Connect- connect a TSP to a Core Services daemon

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_Connect(TSS_HCONTEXT   hLocalContext  , UNICODE*   wszDestination  );
```

## Description

**Tspi_Context_Connect** creates a connetion between the application and the local or remote TSS System.

## Parameters

**hLocalContext**

The handle to the context to be connected.

**wszDestination**

A null terminated unicode string which specifies the local or remote system to which one will be connected. If *wszDestination* is NULL, the connection will be to a local TCS.

## Return Codes

**Tspi_Context_Connect** returns TSS_SUCCESS on success, otherwise one of the following values are returned:

TSS_E_INVALID_HANDLE - *hLocalContext* is an invalid handle.
TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.

## Conforming To

**Tspi_Context_Connect** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_context_create](https://linux.die.net/man/3/tspi_context_create)** (3), **[tspi_context_close](https://linux.die.net/man/3/tspi_context_close)** (3).

## Referenced By

**[tspi_context_getdefaultpolicy](https://linux.die.net/man/3/tspi_context_getdefaultpolicy)** (3), **[tspi_context_gettpmobject](https://linux.die.net/man/3/tspi_context_gettpmobject)** (3)