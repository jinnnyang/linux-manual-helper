---
title: tspi_context_freememory(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_freememory"
---

# tspi_context_freememory(3) - Linux man page

TCG Software Stack Developers Reference

## Name

Tspi_Context_FreeMemory - Free allocated memory for a given context.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_FreeMemory(TSS_HCONTEXT   hContext  , BYTE*   rgbMemory  );
```

## Description

**Tspi_Context_FreeMemory** frees memory allocated by the TSS Service Provider on a per-context basis. This should be used before Tspi_Context_Close is called, to avoid memory leaks.

## Parameters

**hContext**

The *hContext* parameter is the handle to the local context.

**rgbMemory**

The *rgbMemory* parameter is a pointer to the memory block to be freed. If this is NULL, all memory blocks bound to the context are freed.

## Return Codes

**Tspi_Context_FreeMemory** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hContext* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

## Conforming To

**Tspi_Context_FreeMemory** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_context_create](https://linux.die.net/man/3/tspi_context_create)** (3), **[tspi_context_close](https://linux.die.net/man/3/tspi_context_close)** (3).

## Referenced By

**[tspi_context_getdefaultpolicy](https://linux.die.net/man/3/tspi_context_getdefaultpolicy)** (3), **[tspi_context_gettpmobject](https://linux.die.net/man/3/tspi_context_gettpmobject)** (3), **[tspi_tpm_getrandom](https://linux.die.net/man/3/tspi_tpm_getrandom)** (3), **[tspi_tpm_ownergetsrkpubkey](https://linux.die.net/man/3/tspi_tpm_ownergetsrkpubkey)** (3)