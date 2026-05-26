---
title: "gethostname(2): get/set hostname - Linux man page"
source: "https://linux.die.net/man/2/gethostname"
---

# gethostname(2) - Linux man page

## Name

gethostname, sethostname - get/set hostname

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int gethostname(char *** *name* **, size_t** *len* **);  
int sethostname(const char *** *name* **, size_t** *len* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**gethostname** ():
: Since glibc 2.12: _BSD_SOURCE || _XOPEN_SOURCE >= 500  
  || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200112L

**sethostname** ():
: _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

## Description

These system calls are used to access or to change the hostname of the current processor.

**sethostname** () sets the hostname to the value given in the character array *name* . The *len* argument specifies the number of bytes in *name* . (Thus, *name* does not require a terminating null byte.)

**gethostname** () returns the null-terminated hostname in the character array *name* , which has a length of *len* bytes. If the null-terminated hostname is too large to fit, then the name is truncated, and no error is returned (but see NOTES below). POSIX.1-2001 says that if such truncation occurs, then it is unspecified whether the returned buffer includes a terminating null byte.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**

*name* is an invalid address.

**EINVAL**

*len* is negative or, for **sethostname** (), *len* is larger than the maximum allowed size.
**ENAMETOOLONG**
: (glibc **gethostname** ()) *len* is smaller than the actual size. (Before version 2.1, glibc uses **EINVAL** for this case.)

**EPERM**

For **sethostname** (), the caller did not have the **CAP_SYS_ADMIN** capability.

## Conforming To

SVr4, 4.4BSD (these interfaces first appeared in 4.2BSD). POSIX.1-2001 specifies **gethostname** () but not **sethostname** ().

## Notes

SUSv2 guarantees that "Host names are limited to 255 bytes". POSIX.1-2001 guarantees that "Host names (not including the terminating null byte) are limited to **HOST_NAME_MAX** bytes". On Linux, **HOST_NAME_MAX** is defined with the value 64, which has been the limit since Linux 1.0 (earlier kernels imposed a limit of 8 bytes).

**Glibc notes**

The GNU C library does not employ the **gethostname** () system call; instead, it implements **gethostname** () as a library function that calls **[uname](https://linux.die.net/man/2/uname)** (2) and copies up to *len* bytes from the returned *nodename* field into *name* . Having performed the copy, the function then checks if the length of the *nodename* was greater than or equal to *len* , and if it is, then the function returns -1 with *errno* set to **ENAMETOOLONG** ; in this case, a terminating null byte is not included in the returned *name* .

Versions of glibc before 2.2 handle the case where the length of the *nodename* was greater than or equal to *len* differently: nothing is copied into *name* and the function returns -1 with *errno* set to **ENAMETOOLONG** .

## See Also

**[getdomainname](https://linux.die.net/man/2/getdomainname)** (2), **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2), **[uname](https://linux.die.net/man/2/uname)** (2)

## Referenced By

**[collectd.conf](https://linux.die.net/man/5/collectd.conf)** (5), **[csh](https://linux.die.net/man/1/csh)** (1), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_gethostname](https://linux.die.net/man/3/explain_gethostname)** (3), **[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3), **[hostname](https://linux.die.net/man/1/hostname)** (1), **[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5), **[ipsec_rsasigkey](https://linux.die.net/man/8/ipsec_rsasigkey)** (8), **[lsof](https://linux.die.net/man/8/lsof)** (8), **[networkmanager](https://linux.die.net/man/8/networkmanager)** (8), **[pbs_server](https://linux.die.net/man/8/pbs_server)** (8), **[pmhostname](https://linux.die.net/man/1/pmhostname)** (1), **[pmsocks](https://linux.die.net/man/1/pmsocks)** (1), **[rcmd](https://linux.die.net/man/3/rcmd)** (3), **[resolver](https://linux.die.net/man/5/resolver)** (5), **[rwhod](https://linux.die.net/man/8/rwhod)** (8), **[sethostid](https://linux.die.net/man/2/sethostid)** (2), **[sudo_plugin](https://linux.die.net/man/8/sudo_plugin)** (8), **[sysconf](https://linux.die.net/man/3/sysconf)** (3)