---
title: xpacleanup(3) - Linux man page
source: "https://linux.die.net/man/3/xpacleanup"
---

# xpacleanup(3) - Linux man page

## Name

**XPACleanup: release reserved XPA memory**

## Synopsis

```
#include <xpa.h>

void XPACleanup(void);
```

## Description

When XPA is initialized, it allocates a small amount of memory for the access control list, temp directory path, and reserved commands. This memory is found by valgrind to be "still reachable", meaning that "your program didn't free some memory it could have". Calling the *XPACleanup()* routine before exiting the program will free this memory and make valgrind happy.

## See Also

See **xpa** (n) for a list of XPA help pages