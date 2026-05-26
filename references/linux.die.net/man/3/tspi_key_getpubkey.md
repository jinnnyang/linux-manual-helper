---
title: "tspi_key_getpubkey(3): public key of object - Linux man page"
source: "https://linux.die.net/man/3/tspi_key_getpubkey"
---

# tspi_key_getpubkey(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_Key_GetPubKey - get the public key of an object

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Key_GetPubKey(TSS_HKEY   hKey  , UINT32*   pulPubKeyLength  , BYTE**   prgbPubKey  );
```

## Description

**Tspi_Key_GetPubKey** gets the public portion of a given key object.

## Parameters

**hKey**

The *hKey* parameter is the handle of the key object to unload.

**pulPubKeyLength**

The *pulPubKeyLength* parameter receives the length in bytes of the *prgbPubKey* parameter.

**prgbPubKey**

The *prgbPubKey* parameter receives a pointer to the memory block containing the public key blob retrieved for the key object referenced by *hKey* .

## Return Codes

**Tspi_Key_GetPubKey** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hKey* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_Key_GetPubKey** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_key_loadkey](https://linux.die.net/man/3/tspi_key_loadkey)** (3), **[tspi_key_unloadkey](https://linux.die.net/man/3/tspi_key_unloadkey)** (3), **[tspi_key_certifykey](https://linux.die.net/man/3/tspi_key_certifykey)** (3).

## Referenced By

**[tspi_tpm_createendorsementkey](https://linux.die.net/man/3/tspi_tpm_createendorsementkey)** (3), **[tspi_tpm_getpubendorsementkey](https://linux.die.net/man/3/tspi_tpm_getpubendorsementkey)** (3), **[tspi_tpm_ownergetsrkpubkey](https://linux.die.net/man/3/tspi_tpm_ownergetsrkpubkey)** (3)