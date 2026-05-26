---
title: avc_context_to_sid(3) - Linux man page
source: "https://linux.die.net/man/3/avc_context_to_sid"
---

# avc_context_to_sid(3) - Linux man page

## Name

avc_context_to_sid, avc_sid_to_context, avc_get_initial_sid - obtain and manipulate SELinux security ID's.

## Synopsis

**#include <selinux/selinux.h>**

**#include <selinux/avc.h>**

**int avc_context_to_sid(security_context_t** *ctx* **, security_id_t *** *sid* **);**

**int avc_sid_to_context(security_id_t** *sid* **, security_context_t *** *ctx* **);**

**int avc_get_initial_sid(const char *** *name* **, security_id_t *** *sid* **);**

## Description

Security ID's (SID's) are opaque representations of security contexts, managed by the userspace AVC.

**avc_context_to_sid** returns a SID for the given *context* in the memory referenced by *sid* .

**avc_sid_to_context** returns a copy of the context represented by *sid* in the memory referenced by *ctx* . The user must free the copy with ***[freecon](https://linux.die.net/man/3/freecon)** (3)* .

**avc_get_initial_sid** returns a SID for the kernel initial security identifier specified by *name* .

## Return Value

**avc_context_to_sid** and **avc_sid_to_context** return zero on success. On error, -1 is returned and *errno* is set appropriately.

## Errors

**ENOMEM**
: An attempt to allocate memory failed.

## Notes

As of libselinux version 2.0.86, SID's are no longer reference counted. A SID will be valid from the time it is first obtained until the next call to ***[avc_destroy](https://linux.die.net/man/3/avc_destroy)** (3)* . The **sidget** and **sidput** functions, formerly used to adjust the reference count, are no-ops and are deprecated.

## Author

Eamon Walsh <[ewalsh@tycho.nsa.gov](mailto:ewalsh@tycho.nsa.gov)>

## See Also

***[avc_init](https://linux.die.net/man/3/avc_init)** (3)* , ***[avc_has_perm](https://linux.die.net/man/3/avc_has_perm)** (3)* , ***[avc_cache_stats](https://linux.die.net/man/3/avc_cache_stats)** (3)* , ***[avc_add_callback](https://linux.die.net/man/3/avc_add_callback)** (3)* , ***[getcon](https://linux.die.net/man/3/getcon)** (3)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3) **[selinux](https://linux.die.net/man/8/selinux)** (8)*

## Referenced By

**[avc_compute_member](https://linux.die.net/man/3/avc_compute_member)** (3)