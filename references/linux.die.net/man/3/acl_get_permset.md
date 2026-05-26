---
title: acl_get_permset(3) - Linux man page
source: "https://linux.die.net/man/3/acl_get_permset"
---

# acl_get_permset(3) - Linux man page

## Name

**acl_get_permset** - retrieve the permission set from an ACL entry

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_get_permset** ( *acl_entry_t entry_d* , *acl_permset_t *permset_p* );

: 
  ## Description

The **acl_get_permset** () function returns in *permset_p* a descriptor to the permission set in the ACL entry indicated by *entry_d* . Subsequent operations using the returned permission set descriptor operate on the permission set within the ACL entry.

Any ACL entry descriptors that refer to the entry referred to by *entry_d* shall continue to refer to those entries.

## Return Value

The **acl_get_permset** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_get_permset** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  entry_d  is not a validdescriptor for an ACL entry.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_add_perm](https://linux.die.net/man/3/acl_add_perm)** (3), **[acl_clear_perms](https://linux.die.net/man/3/acl_clear_perms)** (3), **[acl_delete_perm](https://linux.die.net/man/3/acl_delete_perm)** (3), **[acl_get_perm](https://linux.die.net/man/3/acl_get_perm)** (3), **[acl_get_qualifier](https://linux.die.net/man/3/acl_get_qualifier)** (3), **[acl_get_tag_type](https://linux.die.net/man/3/acl_get_tag_type)** (3), **[acl_set_permset](https://linux.die.net/man/3/acl_set_permset)** (3), **[acl_set_qualifier](https://linux.die.net/man/3/acl_set_qualifier)** (3), **[acl_set_tag_type](https://linux.die.net/man/3/acl_set_tag_type)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL