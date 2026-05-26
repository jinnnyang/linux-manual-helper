---
title: "setdomainname(2): get/set NIS domain name - Linux man page"
source: "https://linux.die.net/man/2/setdomainname"
---

# setdomainname(2) - Linux man page

## Name

getdomainname, setdomainname - get/set NIS domain name

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int getdomainname(char *** *name* **, size_t** *len* **);  
int setdomainname(const char *** *name* **, size_t** *len* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getdomainname** (), **setdomainname** ():
: _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

## Description

These functions are used to access or to change the NIS domain name of the host system.

**setdomainname** () sets the domain name to the value given in the character array *name* . The *len* argument specifies the number of bytes in *name* . (Thus, *name* does not require a terminating null byte.)

**getdomainname** () returns the null-terminated domain name in the character array *name* , which has a length of *len* bytes. If the null-terminated domain name requires more than *len* bytes, **getdomainname** () returns the first *len* bytes (glibc) or gives an error (libc).

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**setdomainname** () can fail with the following errors:

**EFAULT**

*name* pointed outside of user address space.

**EINVAL**

*len* was negative or too large.

**EPERM**

the caller is unprivileged (Linux: does not have the **CAP_SYS_ADMIN** capability).
**getdomainname** () can fail with the following errors:
**EINVAL**

For **getdomainname** () under libc: *name* is NULL or *name* is longer than *len* bytes.

## Conforming To

POSIX does not specify these calls.

## Notes

Since Linux 1.0, the limit on the length of a domain name, including the terminating null byte, is 64 bytes. In older kernels, it was 8 bytes.

On most Linux architectures (including x86), there is no **getdomainname** () system call; instead, glibc implements **getdomainname** () as a library function that returns a copy of the *domainname* field returned from a call to **[uname](https://linux.die.net/man/2/uname)** (2).

## See Also

**[gethostname](https://linux.die.net/man/2/gethostname)** (2), **[sethostname](https://linux.die.net/man/2/sethostname)** (2), **[uname](https://linux.die.net/man/2/uname)** (2)

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[clone](https://linux.die.net/man/2/clone)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_setdomainname](https://linux.die.net/man/3/explain_setdomainname)** (3), **[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3), **[icmpdnd](https://linux.die.net/man/8/icmpdnd)** (8)