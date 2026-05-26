---
title: "umad_get_pkey(3): pkey index from umad buffer - Linux man page"
source: "https://linux.die.net/man/3/umad_get_pkey"
---

# umad_get_pkey(3) - Linux man page

## Name

umad_get_pkey - get pkey index from umad buffer

## Synopsis

```
#include <infiniband/umad.h>
int umad_get_pkey(void *umad);
```

## Description

**umad_get_pkey()** gets the pkey index from the specified *umad* buffer.

## Return Value

**umad_get_pkey()** returns value of pkey index (or zero if pkey index is not supported by user_mad interface).

## Author

Sasha Khapyorsky <[sashak@voltaire.com](mailto:sashak@voltaire.com)>