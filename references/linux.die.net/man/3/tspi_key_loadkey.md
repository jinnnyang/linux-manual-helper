---
title: "tspi_key_loadkey(3): load key into TPM - Linux man page"
source: "https://linux.die.net/man/3/tspi_key_loadkey"
---

# tspi_key_loadkey(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_Key_LoadKey - load a key into the TPM

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Key_LoadKey(TSS_HKEY   hKey  , TSS_HKEY   hUnwrappingKey  );
```

## Description

**Tspi_Key_LoadKey** loads the key referenced by *hKey* into the TPM.

## Parameters

**hKey**

The *hKey* parameter is the handle of the key object to load.

**hUnwrappingKey**

The *hUnwrappingKey* parameter is the handle of the key which should be used to unwrap the key addressed by *hKey* .

## Return Codes

**Tspi_Key_LoadKey** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: Either *hKey* or *hUnwrappingKey* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_Key_LoadKey** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_key_unloadkey](https://linux.die.net/man/3/tspi_key_unloadkey)** (3), **[tspi_key_getpubkey](https://linux.die.net/man/3/tspi_key_getpubkey)** (3).

## Referenced By

**[tspi_context_loadkeybyuuid](https://linux.die.net/man/3/tspi_context_loadkeybyuuid)** (3), **[tspi_key_convertmigrationblob](https://linux.die.net/man/3/tspi_key_convertmigrationblob)** (3)