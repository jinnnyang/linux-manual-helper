---
title: "acl_equiv_mode(3): check for equivalent ACL - Linux man page"
source: "https://linux.die.net/man/3/acl_equiv_mode"
---

# acl_equiv_mode(3) - Linux man page

## Name

**acl_equiv_mode** - check for an equivalent ACL

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <acl/libacl.h>**

*int*

**acl_equiv_mode** ( *acl_t acl* , *mode_t *mode_p* );

: 
  ## Description

The **acl_equiv_mode** () function checks if the ACL pointed to by the argument *acl* contains only the required ACL entries of tag types ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER, and contains no permissions other that ACL_READ, ACL_WRITE or ACL_EXECUTE. If the ACL has this form, it can can be fully represented with the traditional file permission bits, and is considered equivalent with the traditional file permission bits.

If *acl* is an equivalent ACL and the pointer *mode_p* is not NULL, the value pointed to by *mode_p* is set to the value that defines the same owner, group and other permissions as contained in the ACL.

## Return Value

On success, this function returns the value 0 if *acl* is an equivalent ACL, and the value 1 if *acl* is not an equivalent ACL. On error, the value -1 is returned, and *errno* is set appropriately.

## Errors

If any of the following conditions occur, the **acl_equiv_mode** () function returns the value -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  acl  is not a valid pointer toan ACL.
```

## Standards

This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned).

## See Also

**[acl_from_mode](https://linux.die.net/man/3/acl_from_mode)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Written by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL