---
title: "tspi_key_unloadkey(3): unload key from TPM - Linux man page"
source: "https://linux.die.net/man/3/tspi_key_unloadkey"
---

# tspi_key_unloadkey(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_Key_UnloadKey - unload a key from the TPM

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Key_UnloadKey(TSS_HKEY   hKey  );
```

## Description

**Tspi_Key_UnloadKey** unloads the key referenced by the given key object from the TPM. This call will result in a TPM_EvictKey operation for the specified key.

## Parameters

**hKey**

The *hKey* parameter is the handle of the key object to unload.

## Return Codes

**Tspi_Key_UnloadKey** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hKey* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_Key_UnloadKey** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_key_loadkey](https://linux.die.net/man/3/tspi_key_loadkey)** (3), **[tspi_key_getpubkey](https://linux.die.net/man/3/tspi_key_getpubkey)** (3).

## Referenced By

**[tspi_key_convertmigrationblob](https://linux.die.net/man/3/tspi_key_convertmigrationblob)** (3)