---
title: "acl_copy_entry(3): copy ACL entry - Linux man page"
source: "https://linux.die.net/man/3/acl_copy_entry"
---

# acl_copy_entry(3) - Linux man page

## Name

**acl_copy_entry** - copy an ACL entry

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_copy_entry** ( *acl_entry_t dest_d* , *acl_entry_t src_d* );

: 
  ## Description

The **acl_copy_entry** () function copies the contents of the ACL entry indicated by the *src_d* descriptor to the existing ACL entry indicated by the *dest_d* descriptor. The *src_d* and *dest_d* descriptors may refer to entries in different ACLs.

## Return Value

The **acl_copy_entry** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_copy_entry** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  src_d  or  dest_d  is not a validdescriptor for an ACL entry.
The arguments  src_d  and  dest_d  reference the same ACLentry.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_get_entry](https://linux.die.net/man/3/acl_get_entry)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL

## Referenced By

**[acl_delete_entry](https://linux.die.net/man/3/acl_delete_entry)** (3)