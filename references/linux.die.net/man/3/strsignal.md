---
title: "strsignal(3): return string describing signal - Linux man page"
source: "https://linux.die.net/man/3/strsignal"
---

# strsignal(3) - Linux man page

## Name

strsignal - return string describing signal

## Synopsis

```
#include <string.h>

char *strsignal(int   sig  );

extern const char * const   sys_siglist  [];
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**strsignal** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700 || _POSIX_C_SOURCE >= 200809L
: Before glibc 2.10:
: _GNU_SOURCE

## Description

The **strsignal** () function returns a string describing the signal number passed in the argument *sig* . The string can only be used until the next call to **strsignal** ().

The array *sys_siglist* holds the signal description strings indexed by signal number. The **strsignal** () function should be used if possible instead of this array.

## Return Value

The **strsignal** () function returns the appropriate description string, or an unknown signal message if the signal number is invalid. On some systems (but not on Linux), a NULL pointer may be returned instead for an invalid signal number.

## Conforming To

POSIX.1-2008. Present on Solaris and the BSDs.

## See Also

**[psignal](https://linux.die.net/man/3/psignal)** (3), **[strerror](https://linux.die.net/man/3/strerror)** (3)

## Referenced By

**[signal](https://linux.die.net/man/7/signal)** (7)