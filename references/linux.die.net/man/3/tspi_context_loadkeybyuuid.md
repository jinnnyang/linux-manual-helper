---
title: tspi_context_loadkeybyuuid(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_context_loadkeybyuuid"
---

# tspi_context_loadkeybyuuid(3) - Linux man page

## Name

Tspi_Context_LoadKeyByUUID - load a key that's been registered in persistent storage.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Context_LoadKeyByUUID(TSS_HCONTEXT   hContext  , TSS_FLAG   persistentStorageType  ,
                                      TSS_UUID       uuidData  , TSS_HKEY*   phKey  );
```

## Description

**TSS_Context_LoadKeyByUUID** creates a key object based on the information got from the manager using the UUID and loads the key into the TPM. The persistent storage provides all information to load the parent keys required to load the key associated with the given UUID.

## Parameters

**hContext**

The handle of the context object.

**persistentStorageType**

Flag indicating the persistent storage the key is registered in. Should be either TSS_PS_TYPE_USER ot TSS_PS_TYPE_SYSTEM.

**uuidData**

The UUID of the key by which the key was registered in the persistent storage (TSP or connected TCS).

**phKey**

Receives the handle of the key object representing the loaded key.

## Return Codes

**Tspi_Context_LoadKeyByUUID** returns TSS_SUCCESS on success, otherwise one of the following values are returned:

TSS_E_INVALID_HANDLE - *hContext* is an invalid handle.
TSS_E_BAD_PARAMETER - *persistentStorageType* is not valid.
TSS_E_INTERNAL_ERROR
: An error occurred internal to the TSS.

## Conforming To

**Tspi_Context_LoadKeyByUUID** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

****[tspi_context_loadkeybyblob](https://linux.die.net/man/3/tspi_context_loadkeybyblob)** (3)** , ****[tspi_key_loadkey](https://linux.die.net/man/3/tspi_key_loadkey)** (3)** .

## Referenced By

**[tspi_context_getkeybypublicinfo](https://linux.die.net/man/3/tspi_context_getkeybypublicinfo)** (3), **[tspi_context_getkeybyuuid](https://linux.die.net/man/3/tspi_context_getkeybyuuid)** (3), **[tspi_context_getregisteredkeysbyuuid](https://linux.die.net/man/3/tspi_context_getregisteredkeysbyuuid)** (3), **[tspi_context_getregisteredkeysbyuuid2](https://linux.die.net/man/3/tspi_context_getregisteredkeysbyuuid2)** (3), **[tspi_context_registerkey](https://linux.die.net/man/3/tspi_context_registerkey)** (3), **[tspi_getpolicyobject](https://linux.die.net/man/3/tspi_getpolicyobject)** (3), **[tspi_tpm_collateidentityrequest](https://linux.die.net/man/3/tspi_tpm_collateidentityrequest)** (3)