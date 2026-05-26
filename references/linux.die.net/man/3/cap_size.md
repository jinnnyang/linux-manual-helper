---
title: cap_size(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cap_size"
---

# cap_size(3) - Linux man page

## Name

cap_copy_ext, cap_size, cap_copy_int - capability state external representation translation

## Synopsis

**#include <sys/capability.h>**

**ssize_t cap_size(cap_t** *cap_p* **);**

**ssize_t cap_copy_ext(void *** *ext_p* **, cap_t** *cap_p* **, ssize_t** *size* **);**

**cap_t cap_copy_int(const void *** *ext_p* **);**

Link with *-lcap* .

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMFnWH0SumHeiT_AiJlGz_8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTmPniai4CBeX0JpsJVG89E3kqOsqGiQVLiSvKhTU01H918SunmtzV01HFb0r4Xa6u4PYLa2LP4MHs2gDCWi2-p1lTRdA) These functions translate between internal and external representations of a capability state. The external representation is an exportable, contiguous, persistent representation of a capability state in user-managed space. The internal representation is managed by the capability functions in working storage.

**cap_size** () returns the total length (in bytes) that the capability state in working storage identified by *cap_p* would require when converted by **cap_copy_ext** (). This function is used primarily to determine the amount of buffer space that must be provided to the **cap_copy_ext** () function in order to hold the capability data record created from *cap_p* .

**cap_copy_ext** () copies a capability state in working storage, identified by *cap_p* , from system managed space to user-managed space (pointed to by *ext_p* ) and returns the length of the resulting data record. The size parameter represents the maximum size, in bytes, of the resulting data record. The **cap_copy_ext** () function will do any conversions necessary to convert the capability state from the undefined internal format to an exportable, contiguous, persistent data record. It is the responsibility of the user to allocate a buffer large enough to hold the copied data. The buffer length required to hold the copied data may be obtained by a call to the **cap_size** () function.

**cap_copy_int** () copies a capability state from a capability data record in user-managed space to a new capability state in working storage, allocating any memory necessary, and returning a pointer to the newly created capability state. The function initializes the capability state and then copies the capability state from the record pointed to by *ext_p* into the capability state, converting, if necessary, the data from a contiguous, persistent format to an undefined, internal format. Once copied into internal format, the object can be manipulated by the capability state manipulation functions (see ***[cap_clear](https://linux.die.net/man/3/cap_clear)** (3)* ). Note that the record pointed to by *ext_p* must have been obtained from a previous, successful call to **cap_copy_ext** () for this function to work successfully. The caller should free any releasable memory, when the capability state in working storage is no longer required, by calling **cap_free** () with the *cap_t* as an argument.

## Return Value

**cap_size** () returns the length required to hold a capability data record on success, and -1 on failure.

**cap_copy_ext** () returns the number of bytes placed in the user managed space pointed to by *ext_p* on success, and -1 on failure.

**cap_copy_int** () returns a pointer to the newly created capability state in working storage on success, and NULL on failure.

On failure, **errno** is set to **EINVAL** , **ENOMEM** , or **ERANGE** .

## Conforming to

These functions are specified in the withdrawn POSIX.1e draft specification.

## See Also

***[libcap](https://linux.die.net/man/3/libcap)** (3)* , ***[cap_clear](https://linux.die.net/man/3/cap_clear)** (3)* , ***[cap_from_text](https://linux.die.net/man/3/cap_from_text)** (3)* , ***[cap_get_file](https://linux.die.net/man/3/cap_get_file)** (3)* , ***[cap_get_proc](https://linux.die.net/man/3/cap_get_proc)** (3)* , ***[cap_init](https://linux.die.net/man/3/cap_init)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*