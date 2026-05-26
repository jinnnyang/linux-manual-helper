---
title: "getnetent(3): network entry - Linux man page"
source: "https://linux.die.net/man/3/getnetent"
---

# getnetent(3) - Linux man page

## Name

getnetent, getnetbyname, getnetbyaddr, setnetent, endnetent - get network entry

## Synopsis

```
#include <netdb.h>

struct netent *getnetent(void);

struct netent *getnetbyname(const char *  name  );

struct netent *getnetbyaddr(uint32_t   net  , int   type  );

void setnetent(int   stayopen  );

void endnetent(void);
```

## Description

The **getnetent** () function reads the next entry from the networks database and returns a *netent* structure containing the broken-out fields from the entry. A connection is opened to the database if necessary.

The **getnetbyname** () function returns a *netent* structure for the entry from the database that matches the network *name* .

The **getnetbyaddr** () function returns a *netent* structure for the entry from the database that matches the network number *net* of type *type* . The *net* argument must be in host byte order.

The **setnetent** () function opens a connection to the database, and sets the next entry to the first entry. If *stayopen* is nonzero, then the connection to the database will not be closed between calls to one of the **getnet*** () functions.

The **endnetent** () function closes the connection to the database.

The *netent* structure is defined in *<[netdb.h](https://linux.die.net/include/netdb.h)>* as follows:

: 
  ```
  struct netent {
      char      *n_name;     /* official network name */
      char     **n_aliases;  /* alias list */
      int        n_addrtype; /* net address type */
      uint32_t   n_net;      /* network number */
  }
  ```

The members of the *netent* structure are:
*n_name*

The official name of the network.
*n_aliases*
: A NULL-terminated list of alternative names for the network.

*n_addrtype*
: The type of the network number; always **AF_INET** .

*n_net*

The network number in host byte order.

## Return Value

The **getnetent** (), **getnetbyname** () and **getnetbyaddr** () functions return a pointer to a statically allocated *netent* structure, or a NULL pointer if an error occurs or the end of the file is reached.

## Files

*/etc/networks*

: networks database file

## Conforming To

4.3BSD, POSIX.1-2001.

## Notes

In glibc versions before 2.2, the *net* argument of **getnetbyaddr** () was of type *long* .

## See Also

**[getnetent_r](https://linux.die.net/man/3/getnetent_r)** (3), **[getprotoent](https://linux.die.net/man/3/getprotoent)** (3), **[getservent](https://linux.die.net/man/3/getservent)** (3)  
RFC 1101

## Referenced By

**[endservent](https://linux.die.net/man/3/endservent)** (3), **[getent](https://linux.die.net/man/1/getent)** (1), **[inet_addr](https://linux.die.net/man/3/inet_addr)** (3), **[networks](https://linux.die.net/man/5/networks)** (5), **[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5)