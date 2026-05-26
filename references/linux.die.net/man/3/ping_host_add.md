---
title: "ping_host_add(3): Add host to liboping object - Linux man page"
source: "https://linux.die.net/man/3/ping_host_add"
---

# ping_host_add(3) - Linux man page

## Name

ping_host_add - Add a host to a liboping object

## Synopsis

```
#include <oping.h>

int ping_host_add    (pingobj_t *obj, const char *host);
int ping_host_remove (pingobj_t *obj, const char *host);
```

## Description

The **ping_host_add** method tries to resolve the *host* argument, open a socket and associate everything with the liboping object *obj* .

The *obj* argument is a pointer to an liboping object, as returned by **[ping_construct](https://linux.die.net/man/3/ping_construct)** (3).

The *host* parameter is a '\0' terminated string which is interpreted as a hostname or an IP address. Depending on the address family setting, set with **[ping_setopt](https://linux.die.net/man/3/ping_setopt)** (3), the hostname is resolved to an IPv4 or IPv6 address.

The **ping_host_remove** method looks for *host* within *obj* and remove it if found. It will close the socket and deallocate the memory, too.

The names passed to **ping_host_add** and **ping_host_remove** must match. This name can be queried using **[ping_iterator_get_info](https://linux.die.net/man/3/ping_iterator_get_info)** (3).

## Return Value

If **ping_host_add** succeeds it returns zero. If an error occurs a value less than zero is returned and the last error is saved internally. You can receive the error message using **[ping_get_error](https://linux.die.net/man/3/ping_get_error)** (3).

**ping_host_remove** returns zero upon success and less than zero if it failed. Currently the only reason for failure is that the host isn't found, but this is subject to change. Use **[ping_get_error](https://linux.die.net/man/3/ping_get_error)** (3) to receive the error message.

## See Also

**[ping_construct](https://linux.die.net/man/3/ping_construct)** (3), **[ping_setopt](https://linux.die.net/man/3/ping_setopt)** (3), **[ping_get_error](https://linux.die.net/man/3/ping_get_error)** (3), **[liboping](https://linux.die.net/man/3/liboping)** (3)

## Author

liboping is written by Florian octo Forster <octo at verplant.org>. Its homepage can be found at <[http://verplant.org/liboping/](http://verplant.org/liboping/)>.

(c) 2005-2009 by Florian octo Forster.

## Referenced By

**[ping_iterator_get](https://linux.die.net/man/3/ping_iterator_get)** (3), **[ping_iterator_get_context](https://linux.die.net/man/3/ping_iterator_get_context)** (3)