---
title: acl_free(3) - Linux man page
source: "https://linux.die.net/man/3/acl_free"
---

# acl_free(3) - Linux man page

## Name

**acl_free** - release memory allocated to an ACL data object

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_free** ( *void *obj_p* );

: 
  ## Description

The **acl_free** () function frees any releasable memory currently allocated by to the ACL data object identified by *obj_p* . The argument *obj_p* may identify an ACL, an ACL entry qualifier, or a pointer to a string allocated by the **acl_to_text** () function.

## Return Value

The **acl_free** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_free** () function returns the value -1 and and sets *errno* to the corresponding value:

```
[EINVAL]'                   The value of the argument  obj_p  is invalid.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_copy_int](https://linux.die.net/man/3/acl_copy_int)** (3), **[acl_create_entry](https://linux.die.net/man/3/acl_create_entry)** (3), **[acl_dup](https://linux.die.net/man/3/acl_dup)** (3), **[acl_from_text](https://linux.die.net/man/3/acl_from_text)** (3), acl_get_fd, **[acl_get_file](https://linux.die.net/man/3/acl_get_file)** (3), **[acl_init](https://linux.die.net/man/3/acl_init)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL

## Referenced By

**[acl_get_fd](https://linux.die.net/man/3/acl_get_fd)** (3), **[acl_get_qualifier](https://linux.die.net/man/3/acl_get_qualifier)** (3), **[acl_set_qualifier](https://linux.die.net/man/3/acl_set_qualifier)** (3), **[acl_to_any_text](https://linux.die.net/man/3/acl_to_any_text)** (3), **[acl_to_text](https://linux.die.net/man/3/acl_to_text)** (3)