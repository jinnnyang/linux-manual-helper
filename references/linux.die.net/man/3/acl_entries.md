---
title: "acl_entries(3): return number of entries in ACL - Linux man page"
source: "https://linux.die.net/man/3/acl_entries"
---

# acl_entries(3) - Linux man page

## Name

**acl_entries** - return the number of entries in an ACL

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <acl/libacl.h>**

*int*

**acl_entries** ( *acl_t acl* );

: 
  ## Description

The **acl_entries** () function returns the number of ACL entries that are contained in the ACL referred to by the argument *acl* .

## Return Value

The **acl_entries** () function returns the number of entries in *acl* if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_entries** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  acl  is not a valid pointer toan ACL.
```

## Standards

This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned).

## See Also

**[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Written by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL