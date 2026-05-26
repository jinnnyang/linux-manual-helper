---
title: "err_remove_state(3): free thread's error queue - Linux man page"
source: "https://linux.die.net/man/3/err_remove_state"
---

# err_remove_state(3) - Linux man page

## Name

ERR_remove_state - free a thread's error queue

## Synopsis

```
#include <openssl/err.h>

void ERR_remove_state(unsigned long pid);
```

## Description

*ERR_remove_state()* frees the error queue associated with thread **pid** . If **pid** == 0, the current thread will have its error queue removed.

Since error queue data structures are allocated automatically for new threads, they must be freed when threads are terminated in order to avoid memory leaks.

## Return Value

*ERR_remove_state()* returns no value.

## See Also

**[err](https://linux.die.net/man/3/err)** (3)

## History

*ERR_remove_state()* is available in all versions of SSLeay and OpenSSL.