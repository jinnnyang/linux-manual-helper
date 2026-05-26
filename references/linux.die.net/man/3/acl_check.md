---
title: "acl_check(3): check ACL for validity - Linux man page"
source: "https://linux.die.net/man/3/acl_check"
---

# acl_check(3) - Linux man page

## Name

**acl_check** - check an ACL for validity

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <acl/libacl.h>**

*int*

**acl_check** ( *acl_t acl* , *int *last* );

: 
  ## Description

The **acl_check** () function checks the ACL referred to by the argument *acl* for validity.

The three required entries ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER must exist exactly once in the ACL. If the ACL contains any ACL_USER or ACL_GROUP entries, then an ACL_MASK entry is also required. The ACL may contain at most one ACL_MASK entry.

The user identifiers must be unique among all entries of type ACL_USER. The group identifiers must be unique among all entries of type ACL_GROUP.

If the ACL referred to by *acl* is invalid, **acl_check** () returns a positive error code that indicates which type of error was detected. The following symbolic error codes are defined:

```
ACL_MULTI_ERROR'                      The ACL contains multiple entriesthat have a tag type that may occur at most once.
```

ACL_DUPLICATE_ERROR  
The ACL contains multiple ACL_USER entries with the same user ID, or multiple ACL_GROUP entries with the same group ID.

ACL_MISS_ERROR' A required entry is missing.

ACL_ENTRY_ERROR' The ACL contains an invalid entry tag type.

The **acl_error** () function can be used to translate error codes to text messages.

In addition, if the pointer *last* is not NULL, **acl_check** () assigns the number of the ACL entry at which the error was detected to the value pointed to by *last* . Entries are numbered starting with zero, in the order in which they would be returned by the **acl_get_entry** () function.

## Return Value

If successful, the **acl_check** () function returns 0 if the ACL referred to by *acl* is valid, and a positive error code if the ACL is invalid. Otherwise, a value of -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_check** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  acl  is not a valid pointer toan ACL.
```

## Standards

This is a non-portable, Linux specific extension to the ACL manipulation functions defined in IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned).

## See Also

**[acl_valid](https://linux.die.net/man/3/acl_valid)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Written by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL

## Referenced By

**[acl_calc_mask](https://linux.die.net/man/3/acl_calc_mask)** (3), **[acl_error](https://linux.die.net/man/3/acl_error)** (3)