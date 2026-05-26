---
title: "acl_valid(3): validate ACL - Linux man page"
source: "https://linux.die.net/man/3/acl_valid"
---

# acl_valid(3) - Linux man page

## Name

**acl_valid** - validate an ACL

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_valid** ( *acl_t acl* );

: 
  ## Description

The **acl_valid** () function checks the ACL referred to by the argument *acl* for validity.

The three required entries ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER must exist exactly once in the ACL. If the ACL contains any ACL_USER or ACL_GROUP entries, then an ACL_MASK entry is also required. The ACL may contain at most one ACL_MASK entry.

The user identifiers must be unique among all entries of type ACL_USER. The group identifiers must be unique among all entries of type ACL_GROUP.

## Return Value

The **acl_valid** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_valid** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  acl  is not a valid pointer toan ACL.
The argument  acl  does not point to a valid ACL.
One or more of the required ACL entries is not presentin  acl .
The ACL contains entries that are not unique.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_check](https://linux.die.net/man/3/acl_check)** (3), **[acl_set_file](https://linux.die.net/man/3/acl_set_file)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL

## Referenced By

**[acl_calc_mask](https://linux.die.net/man/3/acl_calc_mask)** (3), **[acl_error](https://linux.die.net/man/3/acl_error)** (3), **[acl_set_fd](https://linux.die.net/man/3/acl_set_fd)** (3)