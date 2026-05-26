---
title: tspi_key_wrapkey(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_key_wrapkey"
---

# tspi_key_wrapkey(3) - Linux man page

## Name

Tspi_Key_WrapKey - wrap a key with the key addressed by hWrappingKey.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Key_WrapKey(TSS_HKEY    hKey  , TSS_HKEY   hWrappingKey  ,
                            TSS_HPCRS   hPcrComposite  );
```

## Description

**TSS_Key_WrapKey** wraps the private key *hKey* using the public key addressed by *hWrappingKey* . If hPcrComposite is not set to NULL (0), the created key blob is bound to its PCR values. The key object addressed by *hKey* must contain the key information needed for the creation. On successful return from this call, *hKey* can be loaded into a TPM. *hKey* must have been created as a migratable key and should have its usage and migrations secrets set using ****[tspi_policy_setsecret](https://linux.die.net/man/3/tspi_policy_setsecret)** (3)** . Also, *hKey* should have had its private key set to either RSA private component, p or q.

## Parameters

**hKey**

The handle of the key object that is wrapped.

**hWrappingKey**

The handle to the key used to wrap the newly created key.

**hPcrComposite**

The handle to an object, if the value of the handle doesn't equal NULL, the newly create key will be bound ot the PCR values described with this object.

## Return Codes

**Tspi_Key_WrapKey** returns TSS_SUCCESS on success, otherwise one of the following values are returned:

TSS_E_INVALID_HANDLE - Either *hKey* , *hWrappingKey* or *hPcrComposite* are invalid handles.
TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.

## Conforming To

**Tspi_Key_WrapKey** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_key_createkey](https://linux.die.net/man/3/tspi_key_createkey)** (3), **[tspi_key_certifykey](https://linux.die.net/man/3/tspi_key_certifykey)** (3), **Tspi_Key_RegisterKey** (3).