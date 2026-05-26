---
title: tspi_getattribuint32(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/tspi_getattribuint32"
---

# tspi_getattribuint32(3) - Linux man page

TCG Software Stack Developers Reference

## Name

Tspi_GetAttribUint32 - get the value of particular attribute associated with a given class or object

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_GetAttribUint32(TSS_HOBJECT   hObject  , TSS_FLAG   attribFlag  ,
                                TSS_FLAG      subFlag  , UINT32*    pulAttrib  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFpeuTg3oywcsJhShV5kdtM&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/264208da-d594-4e2b-ae07-2a1c7c3ccc4d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/264208da-d594-4e2b-ae07-2a1c7c3ccc4d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/766a105e69414ffda862a7a8e87dedad-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/766a105e69414ffda862a7a8e87dedad-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTjLCLDAZlkXPsz9U5ZGRtJCzReJ2LiZELn-qn88DyhcSbIvkx_hgnBrK6vSsdJrdSVnUxmX8aMtYGqb-wBTqSNKGPNsA)

**Tspi_GetAttribUint32** returns a specified uint32 attribute associated with a given class or object. In order to use this command, you must first create an object and then find the attributes you wish to set.

## Parameters

**hObject**

The *hObject* parameter is the handle of the object to retrieve the attribute from.

**attribFlag**

The *attribFlag* parameter indicates the specific attribute to query.

**subFlag**

The *subFlag* parameter also indicates the specific attribute to query.

**pulAttrib**

The *pulAttrib* parameter is a pointer to the location where the attribute value is returned.

## Return Codes

**Tspi_GetAttribUint32** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hObject* is not a valid handle.

TSS_E_INVALID_ATTRIB_FLAG
: *attribFlag* is incorrect.

TSS_E_INVALID_ATTRIB_SUBFLAG
: *subFlag* is incorrect.

TSS_E_INVALID_ATTRIB_DATA
: *pulAttrib* is incorrect.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_GetAttribUint32** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_getattribdata](https://linux.die.net/man/3/tspi_getattribdata)** (3), **[tspi_setattribuint32](https://linux.die.net/man/3/tspi_setattribuint32)** (3), **[tspi_setattribdata](https://linux.die.net/man/3/tspi_setattribdata)** (3).

## Referenced By

**[tspi_context_loadkeybyblob](https://linux.die.net/man/3/tspi_context_loadkeybyblob)** (3)