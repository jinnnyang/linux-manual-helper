---
title: tspi_context_loadkeybyblob(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_loadkeybyblob"
---

# tspi_context_loadkeybyblob(3) - Linux man page

TCG Software Stack Developers Reference

## Name

Tspi_Context_LoadKeyByBlob - load a key into the TPM using the key's blob.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_LoadKeyByBlob(TSS_HCONTEXT   hContext  ,     TSS_HKEY   hUnwrappingKey  ,
                                      UINT32         ulBlobLength  , BYTE*      rgbBlobData  ,
                                      TSS_HKEY*      phKey  );
```

## Description

**Tspi_Context_LoadKeyByBlob** creates a key based on the information gotten by the key blob. It then loads the key into the TPM, which unwraps the key blob by using the key associated with *hUnwrappingKey* . The key blob addressed by hUnwrappingKey must have been already loaded into the TPM. This function returns a handle to the created key object.

## Parameters

**hContext**

The *hContext* parameter is the handle of the context object.

**hUnwrappingKey**

The *hUnwrappingKey* parameter is the handle of the key object which should be used to unwrap the key information associated with *rgbBlobData* .

**rgbBlobData**

The *rgbBlobData* parameter is the wrapped key to load.

**phKey**

The *phKey* parameter receives the handle of the key object representing the loaded key.

## Return Codes

**Tspi_Context_LoadKeyByBlob** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hContext* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_Context_LoadKeyByBlob** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_context_loadkeybyuuid](https://linux.die.net/man/3/tspi_context_loadkeybyuuid)** (3), **[tspi_policy_setsecret](https://linux.die.net/man/3/tspi_policy_setsecret)** (3), **[tspi_getpolicyobject](https://linux.die.net/man/3/tspi_getpolicyobject)** (3), **[tspi_key_createkey](https://linux.die.net/man/3/tspi_key_createkey)** (3), **[tspi_getattribuint32](https://linux.die.net/man/3/tspi_getattribuint32)** (3).