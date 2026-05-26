---
title: "closedir(3): close directory - Linux man page"
source: "https://linux.die.net/man/3/closedir"
---

# closedir(3) - Linux man page

## Name

closedir - close a directory

## Synopsis

```
#include <sys/types.h>
#include <dirent.h>
int closedir(DIR *dirp);
```

## Description

The **closedir** () function closes the directory stream associated with *dirp* . A successful call to **closedir** () also closes the underlying file descriptor associated with *dirp* . The directory stream descriptor *dirp* is not available after this call.

## Return Value

The **closedir** () function returns 0 on success. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: Invalid directory stream descriptor *dirp* .

## Conforming to

SVr4, POSIX.1-2001, 4.3BSD.

## See Also

***[close](https://linux.die.net/man/2/close)** (2)* , ***[opendir](https://linux.die.net/man/3/opendir)** (3)* , ***[readdir](https://linux.die.net/man/3/readdir)** (3)* , ***[rewinddir](https://linux.die.net/man/3/rewinddir)** (3)* , ***[scandir](https://linux.die.net/man/3/scandir)** (3)* , ***[seekdir](https://linux.die.net/man/3/seekdir)** (3)* , ***[telldir](https://linux.die.net/man/3/telldir)** (3)*

## Referenced By

**[dirfd](https://linux.die.net/man/3/dirfd)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_closedir](https://linux.die.net/man/3/explain_closedir)** (3), **[explain_closedir_or_die](https://linux.die.net/man/3/explain_closedir_or_die)** (3)