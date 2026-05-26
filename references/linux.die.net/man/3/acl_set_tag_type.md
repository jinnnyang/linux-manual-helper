---
title: "acl_set_tag_type(3): set tag type of ACL entry - Linux man page"
source: "https://linux.die.net/man/3/acl_set_tag_type"
---

# acl_set_tag_type(3) - Linux man page

## Name

**acl_set_tag_type** - set the tag type of an ACL entry

## Library

Linux Access Control Lists library (libacl, -lacl).

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <sys/acl.h>**

*int*

**acl_set_tag_type** ( *acl_entry_t entry_d* , *acl_tag_t tag_type* );

: 
  ## Description

The **acl_set_tag_type** () function sets the tag type of the ACL entry indicated by the argument *entry_d* to the value of the argument *tag_type* .

Any ACL entry descriptors that refer to the entry referred to by *entry_d* continue to refer to that entry.

## Return Value

The **acl_set_tag_type** () function returns the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Errors

If any of the following conditions occur, the **acl_set_tag_type** () function returns -1 and sets *errno* to the corresponding value:

```
[EINVAL]'                   The argument  entry_d  is not a validdescriptor for an ACL entry.
The argument  tag_type  is not a valid tag type.
```

## Standards

IEEE Std 1003.1e draft 17 ("POSIX.1e", abandoned)

## See Also

**[acl_create_entry](https://linux.die.net/man/3/acl_create_entry)** (3), **[acl_get_permset](https://linux.die.net/man/3/acl_get_permset)** (3), **[acl_get_qualifier](https://linux.die.net/man/3/acl_get_qualifier)** (3), **[acl_get_tag_type](https://linux.die.net/man/3/acl_get_tag_type)** (3), **acl_set_entry** (3), **[acl_set_permset](https://linux.die.net/man/3/acl_set_permset)** (3), **[acl_set_qualifier](https://linux.die.net/man/3/acl_set_qualifier)** (3), **[acl](https://linux.die.net/man/5/acl)** (5)

## Author

Derived from the FreeBSD manual pages written by Robert N M Watson <[rwatson@FreeBSD.org](mailto:rwatson@freebsd.org)>, and adapted for Linux by Andreas Gruenbacher <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>.

Linux ACL March 23, 2002 Linux ACL