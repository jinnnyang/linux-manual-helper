---
title: "mktemp(3): make unique temporary filename - Linux man page"
source: "https://linux.die.net/man/3/mktemp"
---

# mktemp(3) - Linux man page

## Name

mktemp - make a unique temporary filename

## Synopsis

```
#include <stdlib.h>

char *mktemp(char *  template  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**mktemp** ():
: Since glibc 2.12:
: _BSD_SOURCE || _SVID_SOURCE || (_XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED) && !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600)
: Before glibc 2.12:
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

The **mktemp** () function generates a unique temporary filename from *template* . The last six characters of *template* must be XXXXXX and these are replaced with a string that makes the filename unique. Since it will be modified, *template* must not be a string constant, but should be declared as a character array.

## Return Value

The **mktemp** () function always returns *template* . If a unique name was created, the last six bytes of *template* will have been modified in such a way that the resulting name is unique (i.e., does not exist already) If a unique name could not be created, *template* is made an empty string.

## Errors

**EINVAL**

The last six characters of *template* were not XXXXXX.

## Conforming To

4.3BSD, POSIX.1-2001. POSIX.1-2008 removes the specification of **mktemp** ().

## Notes

The prototype is in *<[unistd.h](https://linux.die.net/include/unistd.h)>* for libc4, libc5, glibc1; glibc2 follows the Single UNIX Specification and has the prototype in *<[stdlib.h](https://linux.die.net/include/stdlib.h)>* .

## Bugs

Never use **mktemp** (). Some implementations follow 4.3BSD and replace XXXXXX by the current process ID and a single letter, so that at most 26 different names can be returned. Since on the one hand the names are easy to guess, and on the other hand there is a race between testing whether the name exists and opening the file, every use of **mktemp** () is a security risk. The race is avoided by **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3).

## See Also

**[mkstemp](https://linux.die.net/man/3/mkstemp)** (3), **[tempnam](https://linux.die.net/man/3/tempnam)** (3), **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3), **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_mktemp](https://linux.die.net/man/3/explain_mktemp)** (3), **[explain_mktemp_or_die](https://linux.die.net/man/3/explain_mktemp_or_die)** (3), **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3), **[mktemp](https://linux.die.net/man/1/mktemp)** (1), **[pmrecordsetup](https://linux.die.net/man/3/pmrecordsetup)** (3), **[restore](https://linux.die.net/man/8/restore)** (8), **[sudoers](https://linux.die.net/man/5/sudoers)** (5)