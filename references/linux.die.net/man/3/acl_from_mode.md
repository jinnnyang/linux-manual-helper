---
title: acl_from_mode(3) - Linux man page
source: "https://linux.die.net/man/3/acl_from_mode"
---

# acl_from_mode(3) - Linux man page

## Name

**acl_from_mode** - create an ACL from file permission bits

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <acl/libacl.h>**

*acl_t*

**acl_from_mode** ( *mode_t mode* );

: 
  ## Description

The **acl_from_mode** () function creates a minimal ACL that contains the three entries with tag types ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER, with permissions corresponding to the owner, group, and other permission bits of its argument *mode* .

## Return Value

On success, this function returns a pointer to the working storage. On error, a value of (acl_t)NULL is returned, and *errno* is set appropriately.

## Errors

If any of the following conditions occur, the **acl_from_mode** () function returns a value of (acl_t)NULL and sets *errno* to the corresponding value:

```
[ENOMEM]'                   The ACL working storage requires more memorythan is allowed by the hardware or system-imposedmemory management constraints.
```

## Standards

This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned).

## See Also

**[acl_equiv_mode](https://linux.die.net/man/3/acl_equiv_mode)** (3), **[acl_get_file](https://linux.die.net/man/3/acl_get_file)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Written by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL