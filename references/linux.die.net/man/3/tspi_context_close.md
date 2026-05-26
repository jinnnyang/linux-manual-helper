---
title: tspi_context_close(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_close"
---

# tspi_context_close(3) - Linux man page

## Name

Tspi_Context_Close - destroy a TSP context handle.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_Close(TSS_HCONTEXT   hLocalContext  );
```

## Description

**Tspi_Context_Close** destroys a context by passing in the handle to that context.

## Parameters

**hLocalContext**

The handle to the context to be closed.

## Return Codes

**Tspi_Context_Close** returns TSS_SUCCESS on success, otherwise one of the following values are returned:

TSS_E_INVALID_HANDLE - *hLocalContext* is an invalid handle.
TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.

## Conforming To

**Tspi_Context_Close** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_context_create](https://linux.die.net/man/3/tspi_context_create)** (3), **[tspi_context_connect](https://linux.die.net/man/3/tspi_context_connect)** (3).

## Referenced By

**[tspi_context_freememory](https://linux.die.net/man/3/tspi_context_freememory)** (3), **[tspi_context_getdefaultpolicy](https://linux.die.net/man/3/tspi_context_getdefaultpolicy)** (3), **[tspi_context_gettpmobject](https://linux.die.net/man/3/tspi_context_gettpmobject)** (3)