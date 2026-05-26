---
title: acl_delete_perm(3) - Linux man page
source: "https://linux.die.net/man/3/acl_delete_perm"
---

# acl_delete_perm(3) - Linux man page

## Name

**acl_delete_perm** - delete a permission from an ACL permission set

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_delete_perm** ( *acl_permset_t permset_d* , *acl_perm_t perm* );

: 
  ## Description

The **acl_delete_perm** () function deletes the permission contained in the argument *perm* from the permission set referred to by the argument *permset_d* . An attempt to delete a permission that is not contained in the permission set is not considered an error.

Any existing descriptors that refer to *permset_d* continue to refer to that permission set.

## Return Value

The **acl_delete_perm** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_delete_perm** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  permset_d  is not a validdescriptor for a permission set within an ACL entry.
The argument  perm  does not contain a valid  acl_perm_t value.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_add_perm](https://linux.die.net/man/3/acl_add_perm)** (3), **[acl_clear_perms](https://linux.die.net/man/3/acl_clear_perms)** (3), **[acl_get_perm](https://linux.die.net/man/3/acl_get_perm)** (3), **[acl_get_permset](https://linux.die.net/man/3/acl_get_permset)** (3), **[acl_set_permset](https://linux.die.net/man/3/acl_set_permset)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL