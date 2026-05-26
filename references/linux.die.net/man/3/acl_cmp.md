---
title: "acl_cmp(3): compare two ACLs - Linux man page"
source: "https://linux.die.net/man/3/acl_cmp"
---

# acl_cmp(3) - Linux man page

## Name

**acl_cmp** - compare two ACLs

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <acl/libacl.h>**

*int*

**acl_cmp** ( *acl_t acl1* , *acl_t acl2* );

: 
  ## Description

The **acl_cmp** () function compares the ACLs pointed to by the arguments *acl1* and *acl2* for equality. The two ACLs are considered equal if for each entry in *acl1* there is an entry in *acl2* with matching tag type, qualifier, and permissions, and vice versa.

## Return Value

If successful, the **acl_cmp** () function returns 0 if the two ACLs *acl1* and *acl2* are equal, and 1 if they differ. Otherwise, the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_cmp** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  acl1  is not a valid pointer toan ACL.
The argument  acl2  is not a valid pointer to an ACL.
```

## Standards

This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned).

## See Also

**[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Written by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL