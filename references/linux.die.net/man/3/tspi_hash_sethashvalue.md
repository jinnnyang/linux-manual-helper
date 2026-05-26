---
title: tspi_hash_sethashvalue(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/tspi_hash_sethashvalue"
---

# tspi_hash_sethashvalue(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_Hash_SetHashValue - Sets the hash value of a hash object for non-SHA1 hash objects.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Hash_SetHashValue(TSS_HHASH   hHash  , UINT32   ulHashValueLength  , BYTE*   rgbHashValue  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ5U5dzfGt4kvwf4h6XHPdc&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQQUmPkeEO8Swhf93wfwStRFzNOI4i7mPNXp7bJH17Rf77ksJ4Wlgyr5PA7AW4csg45eo5oQQXcZDDzaDqXVYNe1-X8xQ)

**Tspi_Hash_SetHashValue** sets the hash value of a hash object. If the object was created with the flag TSS_HASH_OTHER, then the hash identifier has to be set by calling **Tspi_SetAttribData** to perform the sign operation.

## Parameters

**hHash**

The handle to the hash object instance whose hash value should be signed.

**ulHashValueLength**

Indicates the length of the hash value data provided at the parameter *rgbHashValue* .

**rgbHashValue**

A pointer to the hash value data.

## Return Codes

**Tspi_Hash_SetHashValue** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hHash* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

TSS_E_HASH_INVALID_LENGTH
: Hash length is inconsistent with hash algorithm.

TSS_E_HASH_NO_DATA
: Hash object has no internal hash value.

## Conforming To

**Tspi_Hash_SetHashValue** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**Tspi_Hash_UpdateHash** (3), **[tspi_hash_sign](https://linux.die.net/man/3/tspi_hash_sign)** (3), **[tspi_hash_gethashvalue](https://linux.die.net/man/3/tspi_hash_gethashvalue)** (3).

## Referenced By

**[tspi_hash_updatehashvalue](https://linux.die.net/man/3/tspi_hash_updatehashvalue)** (3), **[tspi_hash_verifysignature](https://linux.die.net/man/3/tspi_hash_verifysignature)** (3)