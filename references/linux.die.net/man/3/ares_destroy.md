---
title: "ares_destroy(3): Destroy resolver channel - Linux man page"
source: "https://linux.die.net/man/3/ares_destroy"
---

# ares_destroy(3) - Linux man page

## Name

ares_destroy - Destroy a resolver channel

## Synopsis

```
#include <ares.h>void ares_destroy(ares_channel channel)
```

## Description

The **ares_destroy** function destroys the name service channel identified by *channel* , freeing all memory and closing all sockets used by the channel. **ares_destroy** invokes the callbacks for each pending query on the channel, passing a status of **ARES_EDESTRUCTION** . These calls give the callbacks a chance to clean up any state which might have been stored in their arguments.

## See Also

***[ares_init](https://linux.die.net/man/3/ares_init)** (3)* , ***[ares_cancel](https://linux.die.net/man/3/ares_cancel)** (3)*

## Author

Greg Hudson, MIT Information Systems  
Copyright 1998 by the Massachusetts Institute of Technology.

## Referenced By

**[ares_dup](https://linux.die.net/man/3/ares_dup)** (3), **[ares_gethostbyaddr](https://linux.die.net/man/3/ares_gethostbyaddr)** (3), **[ares_gethostbyname](https://linux.die.net/man/3/ares_gethostbyname)** (3), **[ares_getnameinfo](https://linux.die.net/man/3/ares_getnameinfo)** (3), **[ares_query](https://linux.die.net/man/3/ares_query)** (3), **[ares_search](https://linux.die.net/man/3/ares_search)** (3), **[ares_send](https://linux.die.net/man/3/ares_send)** (3)