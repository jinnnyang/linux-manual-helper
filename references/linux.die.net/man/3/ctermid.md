---
title: "ctermid(3): controlling terminal name - Linux man page"
source: "https://linux.die.net/man/3/ctermid"
---

# ctermid(3) - Linux man page

## Name

ctermid - get controlling terminal name

## Synopsis

```
#include <stdio.h>

char *ctermid(char *  s  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**ctermid** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

**ctermid** () returns a string which is the pathname for the current controlling terminal for this process. If *s* is NULL, a static buffer is used, otherwise *s* points to a buffer used to hold the terminal pathname. The symbolic constant **L_ctermid** is the maximum number of characters in the returned pathname.

## Return Value

The pointer to the pathname.

## Conforming To

Svr4, POSIX.1-2001.

## Bugs

The path returned may not uniquely identify the controlling terminal; it may, for example, be */dev/tty* .

It is not assured that the program can open the terminal.

## See Also

**[ttyname](https://linux.die.net/man/3/ttyname)** (3)