---
title: "lber-memory(3): OpenLDAP LBER memory allocators - Linux man page"
source: "https://linux.die.net/man/3/lber-memory"
---

# lber-memory(3) - Linux man page

## Name

ber_memalloc, ber_memcalloc, ber_memrealloc, ber_memfree, ber_memvfree - OpenLDAP LBER memory allocators

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

**#include <lber.h>**

**void *ber_memalloc(ber_len_t** *bytes* **);**

**void *ber_memcalloc(ber_len_t** *nelems* **, ber_len_t** *bytes* **);**

**void *ber_memrealloc(void *** *ptr* **, ber_len_t** *bytes* **);**

**void ber_memfree(void *** *ptr* **);**

**void ber_memvfree(void **** *vec* **);**

## Description

These routines are used to allocate/deallocate memory used/returned by the Lightweight BER library as required by **[lber-encode](https://linux.die.net/man/3/lber-encode)** (3) and **[lber-decode](https://linux.die.net/man/3/lber-decode)** (3). **ber_memalloc** (), **ber_memcalloc** (), **ber_memrealloc** (), and **ber_memfree** () are used exactly like the standard **[malloc](https://linux.die.net/man/3/malloc)** (3), **[calloc](https://linux.die.net/man/3/calloc)** (3), **[realloc](https://linux.die.net/man/3/realloc)** (3), and **[free](https://linux.die.net/man/3/free)** (3) routines, respectively. The **ber_memvfree** () routine is used to free a dynamically allocated array of pointers to arbitrary dynamically allocated objects.

## See Also

**[lber-decode](https://linux.die.net/man/3/lber-decode)** (3), **[lber-encode](https://linux.die.net/man/3/lber-encode)** (3), **[lber-types](https://linux.die.net/man/3/lber-types)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

## Referenced By

**[ldap](https://linux.die.net/man/3/ldap)** (3)