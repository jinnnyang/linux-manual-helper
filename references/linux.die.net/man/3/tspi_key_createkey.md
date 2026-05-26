---
title: tspi_key_createkey(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_key_createkey"
---

# tspi_key_createkey(3) - Linux man page

## Name

Tspi_Key_CreateKey - create a key pair within the TPM, wrapping it with the key addressed by hWrappingKey.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Key_CreateKey(TSS_HKEY   hKey  , TSS_HKEY   hWrappingKey  , TSS_HPCRS   hPcrComposite  );
```

## Description

**TSS_Key_CreateKey** calls the TPM command TPM_CreateWrapKey. If hPcrComposite is not set to NULL, the created key blob is bound to this PCR values. The key object addressed by hKey must contain the key information needed for the creation.

## Parameters

**hKey**

The handle of the key object to create.

**hWrappingKey**

The handle to the key used to wrap the newly created key.

**hPcrComposite**

The handle to an object, if the value of the handle doesn't equal NULL, the newly create key will be bound ot the PCR values described with this object.

## Return Codes

**Tspi_Key_CreateKey** returns TSS_SUCCESS on success, otherwise one of the following values are returned:

TSS_E_INVALID_HANDLE - Either *hKey* , *hWrappingKey* or *hPcrComposite* are invalid parameters.
TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.

## Conforming To

**Tspi_Key_CreateKey** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_key_wrapkey](https://linux.die.net/man/3/tspi_key_wrapkey)** (3), **[tspi_key_certifykey](https://linux.die.net/man/3/tspi_key_certifykey)** (3), **Tspi_Key_RegisterKey** (3).

## Referenced By

**[tspi_context_loadkeybyblob](https://linux.die.net/man/3/tspi_context_loadkeybyblob)** (3), **[tspi_context_unregisterkey](https://linux.die.net/man/3/tspi_context_unregisterkey)** (3), **[tspi_key_createmigrationblob](https://linux.die.net/man/3/tspi_key_createmigrationblob)** (3)