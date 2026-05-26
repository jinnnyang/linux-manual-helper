---
title: tspi_context_gettpmobject(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_gettpmobject"
---

# tspi_context_gettpmobject(3) - Linux man page

TCG Software Stack Developers Reference

## Name

Context_GetTpmObject - get the handle of the TPM object associated with a context.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_GetTpmObject(TSS_HCONTEXT   hContext  , TSS_HTPM*   phTPM  );
```

## Description

**Tspi_Context_GetTpmObject** retrieves the TPM object of a context. Only one instance of this object exists for a given context and implicitly represents a TPM owner. This function is normally called at the beginning of a program, right after the context is established. You must have a context established prior to calling this function.

## Parameters

**hContext**

The *hContext* parameter is the handle of the context object (already existing).

**phTPM**

The *phTPM* parameter is a pointer to where the handle of the TPM will be placed.

## Return Codes

**Tspi_Context_GetTpmObject** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hContext* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more of the parameters is incorrect.

## Conforming To

**Tspi_Context_GetTpmObject** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_context_create](https://linux.die.net/man/3/tspi_context_create)** (3), **[tspi_context_connect](https://linux.die.net/man/3/tspi_context_connect)** (3), **[tspi_context_freememory](https://linux.die.net/man/3/tspi_context_freememory)** (3), **[tspi_context_close](https://linux.die.net/man/3/tspi_context_close)** (3).

## Referenced By

**[tspi_context_getkeybyuuid](https://linux.die.net/man/3/tspi_context_getkeybyuuid)** (3), **[tspi_getpolicyobject](https://linux.die.net/man/3/tspi_getpolicyobject)** (3)