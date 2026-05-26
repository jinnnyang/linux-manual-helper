---
title: xpaclose(3) - Linux man page
source: "https://linux.die.net/man/3/xpaclose"
---

# xpaclose(3) - Linux man page

## Name

**XPAClose: close a persistent XPA client handle**

## Synopsis

```
#include <xpa.h>

void XPAClose(XPA xpa);
```

## Description

XPAClose closes the persistent connections associated with this XPA struct and frees all allocated space. It also closes the open sockets connections to all XPA servers that were opened using this handle.

**Example:**

```
#include <xpa.h>

XPA xpa;
XPAClose(xpa);
```

## See Also

See **xpa** (n) for a list of XPA help pages