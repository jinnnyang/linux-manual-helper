---
title: "cap_get_fd(3): capability change on files - Linux man pagetemu"
source: "https://linux.die.net/man/3/cap_get_fd"
---

# cap_get_fd(3) - Linux man page

## Name

cap_get_file, cap_set_file, cap_get_fd, cap_set_fd - capability manipulation on files

## Synopsis

**#include <sys/capability.h>**

**cap_t cap_get_file(const char *** *path_p* **);**

**int cap_set_file(const char *** *path_p* **, cap_t** *cap_p* **);**

**cap_t cap_get_fd(int** *fd* **);**

**int cap_set_fd(int** *fd* **, cap_t** *caps* **);**

Link with *-lcap* .

## Description

**cap_get_file** () and **cap_get_fd** () allocate a capability state in working storage and set it to represent the capability state of the pathname pointed to by *path_p* or the file open on descriptor *fd* . These functions return a pointer to the newly created capability state. The effects of reading the capability state from any file other than a regular file is undefined. The caller should free any releasable memory, when the capability state in working storage is no longer required, by calling **cap_free** () with the used *cap_t* as an argument.

**cap_set_file** () and **cap_set_fd** () set the values for all capability flags for all capabilities for the pathname pointed to by *path_p* or the file open on descriptor *fd* , with the capability state identified by *cap_p* . The new capability state of the file is completely determined by the contents of *cap_p* . A NULL value for *cap_p* is used to indicate that capabilities for the file should be deleted. For these functions to succeed, the calling process must have the effective capability, **CAP_SETFCAP** , enabled and either the effective user ID of the process must match the file owner or the calling process must have the **CAP_FOWNER** flag in its effective capability set. The effects of writing the capability state to any file type other than a regular file are undefined.

## Return Value

**cap_get_file** () and **cap_get_fd** () return a non-NULL value on success, and NULL on failure.

**cap_set_file** () and **cap_set_fd** () return zero on success, and -1 on failure.

On failure, *errno* is set to **EACCES** , **EBADFD** , **ENAMETOOLONG** , **ENOENT** , **ENOMEM** , **ENOTDIR** , **EPERM** , or **EROFS** .

## Conforming to

These functions are specified by withdrawn POSIX.1e draft specification.

## Notes

Support for file capabilities is provided on Linux since version 2.6.24.

On Linux, the file Effective set is a single bit. If it is enabled, then all Permitted capabilities are enabled in the Effective set of the calling process when the file is executed; otherwise, no capabilities are enabled in the process's Effective set following an ***[execve](https://linux.die.net/man/2/execve)** (2)* . Because the file Effective set is a single bit, if any capability is enabled in the Effective set of the *cap_t* given to **cap_set_file** () or **cap_set_fd** (), then all capabilities whose Permitted or Inheritable flag is enabled must also have the Effective flag enabled. Conversely, if the Effective bit is enabled on a file, then the *cap_t* returned by **cap_get_file()** and **cap_get_fd()** will have the Effective flag enabled for each capability that has the Permitted or Inheritable flag enabled.

## See Also

***[libcap](https://linux.die.net/man/3/libcap)** (3)* , ***[cap_clear](https://linux.die.net/man/3/cap_clear)** (3)* , ***[cap_copy_ext](https://linux.die.net/man/3/cap_copy_ext)** (3)* , ***[cap_from_text](https://linux.die.net/man/3/cap_from_text)** (3)* , ***[cap_get_proc](https://linux.die.net/man/3/cap_get_proc)** (3)* , ***[cap_init](https://linux.die.net/man/3/cap_init)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJKORTWAhukNEXXTEIRKLsk&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQbH9-5DSa5IL8cVH5-g_Y3Qqyn8ef3JIYnLq8Uq-HVjnWYKgjDBivN-y1ZPJCI3eSRRqC01GgXtu06EriM9x8YFyg1QQ)