---
title: ping_iterator_get_context(3) - Linux man page
source: "https://linux.die.net/man/3/ping_iterator_get_context"
---

# ping_iterator_get_context(3) - Linux man page

## Name

ping_iterator_get_context, ping_iterator_set_context - Store host-dependent data

## Synopsis

```
#include <oping.h>

void *ping_iterator_get_context (pingobj_iter_t *iter);
void  ping_iterator_set_context (pingobj_iter_t *iter, void *context);
```

## Description

**ping_iterator_set_context** can be used to store host-specific data within the liboping structures. This data can be received again by calling **ping_iterator_get_context** . The data itself is never touched by liboping. If you call ping_host_remove (see **[ping_host_add](https://linux.die.net/man/3/ping_host_add)** (3)) or ping_destroy (see **[ping_construct](https://linux.die.net/man/3/ping_construct)** (3)) and the context is not NULL liboping will assume you know what you're doing and simply ignore the fact this might be a memory leak.

The *iter* argument is an iterator object as returned by **[ping_iterator_get](https://linux.die.net/man/3/ping_iterator_get)** (3) and ping_iterator_next.

The *context* argument of **ping_iterator_set_context** is a pointer to anything and may be NULL .

## Return Value

**ping_iterator_get_context** returns the same pointer previously passed to **ping_iterator_set_context** or NULL if **ping_iterator_set_context** has never been called before.

## See Also

**[ping_iterator_get](https://linux.die.net/man/3/ping_iterator_get)** (3), **[ping_construct](https://linux.die.net/man/3/ping_construct)** (3), **[ping_host_add](https://linux.die.net/man/3/ping_host_add)** (3), **[liboping](https://linux.die.net/man/3/liboping)** (3)

## Author

liboping is written by Florian octo Forster <octo at verplant.org>. Its homepage can be found at <[http://verplant.org/liboping/](http://verplant.org/liboping/)>.

(c) 2005-2009 by Florian octo Forster.