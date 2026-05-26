---
title: cap_init(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cap_init"
---

# cap_init(3) - Linux man page

## Name

cap_init, cap_free, cap_dup - capability data object storage management

## Synopsis

**#include <sys/capability.h>**

**cap_t cap_init(void);**

**int cap_free(void *** *obj_d* **);**

**cap_t cap_dup(cap_t** *cap_p* **);**

Link with *-lcap* .

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGJgMNVsrMDlxcaYG7H-E9s&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRw6zVNxaF1xPvTT_5EFg6didRfeE2C3LfFpezV1tCtu72SCKH3-yOlfj6N3-_37bldAdCbbqWrpiAnHsZjAp5HVsvktA) The capabilities associated with a file or process are never edited directly. Instead, working storage is allocated to contain a representation of the capability state. Capabilities are edited and manipulated only within this working storage area. Once editing of the capability state is complete, the updated capability state is used to replace the capability state associated with the file or process.

**cap_init** () creates a capability state in working storage and returns a pointer to the capability state. The initial value of all flags are cleared. The caller should free any releasable memory, when the capability state in working storage is no longer required, by calling **cap_free** () with the *cap_t* as an argument.

**cap_free** () liberates any releasable memory that has been allocated to the capability state identified by *obj_d* . The *obj_d* argument may identify either a *cap_t* entity, or a *char* * entity allocated by the **cap_to_text** () function.

**cap_dup** () returns a duplicate capability state in working storage given by the source object *cap_p* , allocating any memory necessary, and returning a pointer to the newly created capability state. Once duplicated, no operation on either capability state affects the other in any way. When the duplicated capability state in working storage is no longer required, the caller should free any releasable memory by calling **cap_free** () with the *cap_t* as an argument.

## Return Value

**cap_init** () and **cap_dup** () return a non-NULL value on success, and NULL on failure.

**cap_free** () returns zero on success, and -1 on failure.

On failure, *errno* is set to **EINVAL** or **ENOMEM** .

## Conforming to

These functions are specified in the withdrawn POSIX.1e draft specification.

## See Also

***[libcap](https://linux.die.net/man/3/libcap)** (3)* , ***[cap_clear](https://linux.die.net/man/3/cap_clear)** (3)* , ***[cap_copy_ext](https://linux.die.net/man/3/cap_copy_ext)** (3)* , ***[cap_from_text](https://linux.die.net/man/3/cap_from_text)** (3)* , ***[cap_get_file](https://linux.die.net/man/3/cap_get_file)** (3)* , ***[cap_get_proc](https://linux.die.net/man/3/cap_get_proc)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Referenced By

**[cap_to_text](https://linux.die.net/man/3/cap_to_text)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGJgMNVsrMDlxcaYG7H-E9s&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRqKIWA3bzZtBBR1GbGvZetZ4TW-p-28xrB2jM3iR6OpCqLtbKvvsqjb987Z2jSuUTZoCcStHgnOEklukys-xX2_JPzIA)