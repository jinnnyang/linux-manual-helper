---
title: tspi_context_getdefaultpolicy(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_getdefaultpolicy"
---

# tspi_context_getdefaultpolicy(3) - Linux man page

TCG Software Stack Developers Reference

## Name

Tspi_Context_GetDefaultPolicy - Get a handle to the default policy object of a given context.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_GetDefaultPolicy(TSS_HCONTEXT   hContext  , TSS_HPOLICY   *phPolicy  );
```

## Description

**Tspi_Context_GetDefaultPolicy** determines what policy is used by all of the keys in a given context.

## Parameters

**hContext**

The *hContext* parameter is the handle of the context object.

**phPolicy**

The *phPolicy* parameter receives the handle of the default policy object bound to the context.

## Return Codes

**Tspi_Context_GetDefaultPolicy** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hContext* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

## Conforming To

**Tspi_Context_GetDefaultPolicy** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_context_create](https://linux.die.net/man/3/tspi_context_create)** (3), **[tspi_context_connect](https://linux.die.net/man/3/tspi_context_connect)** (3), **[tspi_context_freememory](https://linux.die.net/man/3/tspi_context_freememory)** (3), **[tspi_context_close](https://linux.die.net/man/3/tspi_context_close)** (3).