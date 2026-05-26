---
title: "posix_fallocate(3): allocate file space - Linux man page"
source: "https://linux.die.net/man/3/posix_fallocate"
---

# posix_fallocate(3) - Linux man page

## Name

posix_fallocate - allocate file space

## Synopsis

```
#include <fcntl.h>

int posix_fallocate(int   fd  , off_t   offset  , off_t   len  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**posix_fallocate** ():
: _XOPEN_SOURCE >= 600 || _POSIX_C_SOURCE >= 200112L

## Description

The function **posix_fallocate** () ensures that disk space is allocated for the file referred to by the descriptor *fd* for the bytes in the range starting at *offset* and continuing for *len* bytes. After a successful call to **posix_fallocate** (), subsequent writes to bytes in the specified range are guaranteed not to fail because of lack of disk space.

If the size of the file is less than *offset* + *len* , then the file is increased to this size; otherwise the file size is left unchanged.

## Return Value

**posix_fallocate** () returns zero on success, or an error number on failure. Note that *errno* is not set.

## Errors

**EBADF**

*fd* is not a valid file descriptor, or is not opened for writing.

**EFBIG**

*offset+len* exceeds the maximum file size.

**EINVAL**

*offset* was less than 0, or *len* was less than or equal to 0.

**ENODEV**

*fd* does not refer to a regular file.

**ENOSPC**

There is not enough space left on the device containing the file referred to by *fd* .

**ESPIPE**

*fd* refers to a pipe.

## Versions

**posix_fallocate** () is available since glibc 2.1.94.

## Conforming To

POSIX.1-2001.

POSIX.1-2008 says that an implementation *shall* give the **EINVAL** error if *len* was 0, or *offset* was less than 0. POSIX.1-2001 says that an implementation *shall* give the **EINVAL** error if *len* is less than 0, or *offset* was less than 0, and *may* give the error if *len* equals zero.

## See Also

**[fallocate](https://linux.die.net/man/1/fallocate)** (1), **[fallocate](https://linux.die.net/man/2/fallocate)** (2), **[lseek](https://linux.die.net/man/2/lseek)** (2), **[posix_fadvise](https://linux.die.net/man/2/posix_fadvise)** (2)

## Referenced By

**[aria2c](https://linux.die.net/man/1/aria2c)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3)