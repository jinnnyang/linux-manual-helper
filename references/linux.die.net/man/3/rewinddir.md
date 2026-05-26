---
title: "rewinddir(3): reset directory stream - Linux man page"
source: "https://linux.die.net/man/3/rewinddir"
---

# rewinddir(3) - Linux man page

## Name

rewinddir - reset directory stream

## Synopsis

```
#include <sys/types.h>
#include <dirent.h>
void rewinddir(DIR *dirp);
```

## Description

The **rewinddir** () function resets the position of the directory stream *dirp* to the beginning of the directory.

## Return Value

The **rewinddir** () function returns no value.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## See Also

***[closedir](https://linux.die.net/man/3/closedir)** (3)* , ***[opendir](https://linux.die.net/man/3/opendir)** (3)* , ***[readdir](https://linux.die.net/man/3/readdir)** (3)* , ***[scandir](https://linux.die.net/man/3/scandir)** (3)* , ***[seekdir](https://linux.die.net/man/3/seekdir)** (3)* , ***[telldir](https://linux.die.net/man/3/telldir)** (3)*

## Referenced By

**[dirfd](https://linux.die.net/man/3/dirfd)** (3)