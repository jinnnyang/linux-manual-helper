---
title: ldap_memvfree(3) - Linux man page
source: "https://linux.die.net/man/3/ldap_memvfree"
---

# ldap_memvfree(3) - Linux man page

## Name

ldap_memfree, ldap_memvfree, ldap_memalloc, ldap_memcalloc, ldap_memrealloc, ldap_strdup - LDAP memory allocation routines

## Library

OpenLDAP LDAP (libldap, -lldap)

## Synopsis

**#include <ldap.h>**

**void ldap_memfree(void *** *p* **);**

**void ldap_memvfree(void **** *v* **);**

**void *ldap_memalloc(ber_len_t** *s* **);**

**void *ldap_memcalloc(ber_len_t** *n* **, ber_len_t** *s* **);**

**void *ldap_memrealloc(void *** *p* **, ber_len_t** *s* **);**

**char *ldap_strdup(LDAP_CONST char *** *p* **);**

## Description

These routines are used to allocate/deallocate memory used/returned by the LDAP library. **ldap_memalloc** (), **ldap_memcalloc** (), **ldap_memrealloc** (), and **ldap_memfree** () are used exactly like the standard **[malloc](https://linux.die.net/man/3/malloc)** (3), **[calloc](https://linux.die.net/man/3/calloc)** (3), **[realloc](https://linux.die.net/man/3/realloc)** (3), and **[free](https://linux.die.net/man/3/free)** (3) routines, respectively. The **ldap_memvfree** () routine is used to free a dynamically allocated array of pointers to arbitrary dynamically allocated objects. The **ldap_strdup** () routine is used exactly like the standard **[strdup](https://linux.die.net/man/3/strdup)** (3) routine.

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

## Referenced By

**[ldap_parse_result](https://linux.die.net/man/3/ldap_parse_result)** (3), **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3)