---
title: seekdir(3) - Linux man page
source: "https://linux.die.net/man/3/seekdir"
---

# seekdir(3) - Linux man page

## Name

seekdir - set the position of the next readdir() call in the directory stream.

## Synopsis

```
#include <dirent.h>

void seekdir(DIR *  dirp  , long   offset  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**seekdir** (): _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE

## Description

The **seekdir** () function sets the location in the directory stream from which the next **[readdir](https://linux.die.net/man/2/readdir)** (2) call will start. **seekdir** () should be used with an *offset* returned by **[telldir](https://linux.die.net/man/3/telldir)** (3).

## Return Value

The **seekdir** () function returns no value.

## Conforming To

4.3BSD, POSIX.1-2001.

## Notes

In glibc up to version 2.1.1, the type of the *offset* argument was *off_t* . POSIX.1-2001 specifies *long* , and this is the type used since glibc 2.1.2.

## See Also

**[lseek](https://linux.die.net/man/2/lseek)** (2), **[closedir](https://linux.die.net/man/3/closedir)** (3), **[opendir](https://linux.die.net/man/3/opendir)** (3), **[readdir](https://linux.die.net/man/3/readdir)** (3), **[rewinddir](https://linux.die.net/man/3/rewinddir)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[telldir](https://linux.die.net/man/3/telldir)** (3)

## Referenced By

**[dirfd](https://linux.die.net/man/3/dirfd)** (3), **[star](https://linux.die.net/man/1/star)** (1)