---
title: "acl_delete_entry(3): delete ACL entry - Linux man page"
source: "https://linux.die.net/man/3/acl_delete_entry"
---

# acl_delete_entry(3) - Linux man page

## Name

**acl_delete_entry** - delete an ACL entry

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_delete_entry** ( *acl_t acl* , *acl_entry_t entry_d* );

: 
  ## Description

The **acl_delete_entry** () function removes the ACL entry indicated by the *entry_d* descriptor from the ACL pointed to by *acl* . Any existing ACL entry descriptors that refer to entries in *acl* other than that referred to by *entry_d* continue to refer to the same entries. The argument *entry_d* and any other ACL entry descriptors that refer to the same ACL entry are undefined after this function completes. Any existing ACL pointers that refer to the ACL referred to by *acl* continue to refer to the ACL.

## Return Value

The **acl_delete_entry** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_delete_entry** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  acl_p  is not a valid pointer toan ACL.
The argument  entry_d  is not a valid pointer to an ACLentry.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_copy_entry](https://linux.die.net/man/3/acl_copy_entry)** (3), **[acl_create_entry](https://linux.die.net/man/3/acl_create_entry)** (3), **[acl_get_entry](https://linux.die.net/man/3/acl_get_entry)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL