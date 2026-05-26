---
title: "getprotoent(3): protocol entry - Linux man page"
source: "https://linux.die.net/man/3/getprotoent"
---

# getprotoent(3) - Linux man page

## Name

getprotoent, getprotobyname, getprotobynumber, setprotoent, endprotoent - get protocol entry

## Synopsis

```
#include <netdb.h>

struct protoent *getprotoent(void);

struct protoent *getprotobyname(const char *  name  );

struct protoent *getprotobynumber(int   proto  );

void setprotoent(int   stayopen  );

void endprotoent(void);
```

## Description

The **getprotoent** () function reads the next entry from the protocols database (see **[protocols](https://linux.die.net/man/5/protocols)** (5)) and returns a *protoent* structure containing the broken-out fields from the entry. A connection is opened to the database if necessary.

The **getprotobyname** () function returns a *protoent* structure for the entry from the database that matches the protocol name *name* . A connection is opened to the database if necessary.

The **getprotobynumber** () function returns a *protoent* structure for the entry from the database that matches the protocol number *number* . A connection is opened to the database if necessary.

The **setprotoent** () function opens a connection to the database, and sets the next entry to the first entry. If *stayopen* is nonzero, then the connection to the database will not be closed between calls to one of the **getproto*** () functions.

The **endprotoent** () function closes the connection to the database.

The *protoent* structure is defined in *<[netdb.h](https://linux.die.net/include/netdb.h)>* as follows:

: 
  ```
  struct protoent {
      char  *p_name;       /* official protocol name */
      char **p_aliases;    /* alias list */
      int    p_proto;      /* protocol number */
  }
  ```

The members of the *protoent* structure are:
*p_name*

The official name of the protocol.
*p_aliases*
: A NULL-terminated list of alternative names for the protocol.

*p_proto*
: The protocol number.

## Return Value

The **getprotoent** (), **getprotobyname** () and **getprotobynumber** () functions return a pointer to a statically allocated *protoent* structure, or a NULL pointer if an error occurs or the end of the file is reached.

## Files

*/etc/protocols*

: protocol database file

## Conforming To

4.3BSD, POSIX.1-2001.

## See Also

**[getnetent](https://linux.die.net/man/3/getnetent)** (3), **[getprotoent_r](https://linux.die.net/man/3/getprotoent_r)** (3), **[getservent](https://linux.die.net/man/3/getservent)** (3), **[protocols](https://linux.die.net/man/5/protocols)** (5)

## Referenced By

**[endservent](https://linux.die.net/man/3/endservent)** (3), **[getent](https://linux.die.net/man/1/getent)** (1), **[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5), **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2), **[socket](https://linux.die.net/man/2/socket)** (2)