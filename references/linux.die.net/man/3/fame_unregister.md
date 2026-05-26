---
title: fame_unregister(3) - Linux man page
source: "https://linux.die.net/man/3/fame_unregister"
---

# fame_unregister(3) - Linux man page

## Name

fame_unregister - unregister a type from the library

## Synopsis

```
#include <fame.h>
void fame_unregister(fame_context_t *context, char const *type);
```

## Description

**fame_unregister()** is used to release the a object-type association.

*context* is the context handle previously returned by *fame_open*

*type* is the type identifier to be released.

## See Also

*****[fame_open](https://linux.die.net/man/3/fame_open)** (3) **[fame_init](https://linux.die.net/man/3/fame_init)** (3) **[fame_register](https://linux.die.net/man/3/fame_register)** (3) **[fame_get_object](https://linux.die.net/man/3/fame_get_object)** (3)***