---
title: "getnetgrent(3): handle network group entries - Linux man page"
source: "https://linux.die.net/man/3/getnetgrent"
---

# getnetgrent(3) - Linux man page

## Name

setnetgrent, endnetgrent, getnetgrent, getnetgrent_r, innetgr - handle network group entries

## Synopsis

```
#include <netdb.h>

int setnetgrent(const char *  netgroup  );

void endnetgrent(void);

int getnetgrent(char **  host  , char **  user  , char **  domain  );

int getnetgrent_r(char **  host  , char **  user  ,
                  char **  domain  , char *  buf  , int   buflen  );

int innetgr(const char *  netgroup  , const char *  host  ,
            const char *  user  , const char *  domain  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**setnetgrent** (), **endnetgrent** (), **getnetgrent** (), **getnetgrent_r** (), **innetgr** (): _BSD_SOURCE || _SVID_SOURCE

## Description

The *netgroup* is a SunOS invention. A netgroup database is a list of string triples ( *hostname* , *username* , *domainname* ) or other netgroup names. Any of the elements in a triple can be empty, which means that anything matches. The functions described here allow access to the netgroup databases. The file */etc/nsswitch.conf* defines what database is searched.

The **setnetgrent** () call defines the netgroup that will be searched by subsequent **getnetgrent** () calls. The **getnetgrent** () function retrieves the next netgroup entry, and returns pointers in *host* , *user* , *domain* . A NULL pointer means that the corresponding entry matches any string. The pointers are valid only as long as there is no call to other netgroup-related functions. To avoid this problem you can use the GNU function **getnetgrent_r** () that stores the strings in the supplied buffer. To free all allocated buffers use **endnetgrent** ().

In most cases you only want to check if the triplet ( *hostname* , *username* , *domainname* ) is a member of a netgroup. The function **innetgr** () can be used for this without calling the above three functions. Again, a NULL pointer is a wildcard and matches any string. The function is thread-safe.

## Return Value

These functions return 1 on success and 0 for failure.

## Files

*/etc/netgroup  
/etc/nsswitch.conf*

## Conforming To

These functions are not in POSIX.1-2001, but **setnetgrent** (), **endnetgrent** (), **getnetgrent** (), and **innetgr** () are available on most UNIX systems. **getnetgrent_r** () is not widely available on other systems.

## Notes

In the BSD implementation, **setnetgrent** () returns void.

## See Also

**[sethostent](https://linux.die.net/man/3/sethostent)** (3), **[setprotoent](https://linux.die.net/man/3/setprotoent)** (3), **[setservent](https://linux.die.net/man/3/setservent)** (3)

## Referenced By

**[getent](https://linux.die.net/man/1/getent)** (1), **[netgroup](https://linux.die.net/man/5/netgroup)** (5), **[revnetgroup](https://linux.die.net/man/8/revnetgroup)** (8)