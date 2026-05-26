---
title: "acl_from_text(3): create ACL from text - Linux man page"
source: "https://linux.die.net/man/3/acl_from_text"
---

# acl_from_text(3) - Linux man page

## Name

**acl_from_text** - create an ACL from text

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*acl_t*

**acl_from_text** ( *const char *buf_p* );

: 
  ## Description

The **acl_from_text** () function converts the text form of the ACL referred to by *buf_p* into the internal form of an ACL and returns a pointer to the working storage that contains the ACL. The **acl_from_text** () function accepts as input the long text form and short text form of an ACL as described in **[acl](https://linux.die.net/man/5/acl)** (5).

This function may cause memory to be allocated. The caller should free any releasable memory, when the new ACL is no longer required, by calling **[acl_free](https://linux.die.net/man/3/acl_free)** (3) with the *(void*)acl_t* returned by **acl_from_text** () as an argument.

## Return Value

On success, this function returns a pointer to the working storage. On error, a value of (acl_t)NULL is returned, and *errno* is set appropriately.

## Errors

If any of the following conditions occur, the **acl_from_text** () function returns a value of (acl_t)NULL and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  buf_p  cannot be translated intoan ACL.
```

[ENOMEM]' The *acl_t* to be returned requires more memory than is allowed by the hardware or system-imposed memory management constraints.

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_free](https://linux.die.net/man/3/acl_free)** (3), **[acl_get_entry](https://linux.die.net/man/3/acl_get_entry)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL

## Referenced By

**[acl_to_any_text](https://linux.die.net/man/3/acl_to_any_text)** (3), **[chacl](https://linux.die.net/man/1/chacl)** (1)