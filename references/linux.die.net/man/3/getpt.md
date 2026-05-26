---
title: "getpt(3): open pseudoterminal master - Linux man page"
source: "https://linux.die.net/man/3/getpt"
---

# getpt(3) - Linux man page

## Name

getpt - open the pseudoterminal master (PTM)

## Synopsis

```
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<stdlib.h>
int getpt(void);
```

## Description

**getpt** () opens a pseudoterminal master and returns its file descriptor. It is equivalent to

```
open(/dev/ptmx, O_RDWR | O_NOCTTY);
```

on Linux systems, though the pseudoterminal master is located elsewhere on some systems that use GNU Libc.

## Return Value

**getpt** () returns an open file descriptor upon successful completion. Otherwise, it returns -1 and sets *errno* to indicate the error.

## Errors

**getpt** () can fail with various errors described in ***[open](https://linux.die.net/man/2/open)** (2)* .

## Versions

**getpt** () is provided in glibc since version 2.1.

## Conforming to

**getpt** () is glibc-specific; use ***[posix_openpt](https://linux.die.net/man/3/posix_openpt)** (3)* instead.

## See Also

***[grantpt](https://linux.die.net/man/3/grantpt)** (3)* , ***[posix_openpt](https://linux.die.net/man/3/posix_openpt)** (3)* , ***[ptsname](https://linux.die.net/man/3/ptsname)** (3)* , ***[unlockpt](https://linux.die.net/man/3/unlockpt)** (3)* , ***[ptmx](https://linux.die.net/man/4/ptmx)** (4)* , ***[pty](https://linux.die.net/man/7/pty)** (7)*

## Referenced By

**[pts](https://linux.die.net/man/4/pts)** (4)