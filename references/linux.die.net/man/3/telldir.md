---
title: telldir(3) - Linux man page
source: "https://linux.die.net/man/3/telldir"
---

# telldir(3) - Linux man page

## Name

telldir - return current location in directory stream

## Synopsis

```
#include <dirent.h>

long telldir(DIR *  dirp  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**telldir** (): _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE

## Description

The **telldir** () function returns the current location associated with the directory stream *dirp* .

## Return Value

On success, the **telldir** () function returns the current location in the directory stream. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**

Invalid directory stream descriptor *dirp* .

## Conforming To

4.3BSD, POSIX.1-2001.

## Notes

In glibc up to version 2.1.1, the return type of **telldir** () was *off_t* . POSIX.1-2001 specifies *long* , and this is the type used since glibc 2.1.2.

## See Also

**[closedir](https://linux.die.net/man/3/closedir)** (3), **[opendir](https://linux.die.net/man/3/opendir)** (3), **[readdir](https://linux.die.net/man/3/readdir)** (3), **[rewinddir](https://linux.die.net/man/3/rewinddir)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[seekdir](https://linux.die.net/man/3/seekdir)** (3)

## Referenced By

**[dirfd](https://linux.die.net/man/3/dirfd)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_telldir](https://linux.die.net/man/3/explain_telldir)** (3), **[explain_telldir_or_die](https://linux.die.net/man/3/explain_telldir_or_die)** (3), **[star](https://linux.die.net/man/1/star)** (1)