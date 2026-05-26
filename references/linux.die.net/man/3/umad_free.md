---
title: "umad_free(3): frees memory of umad buffers - Linux man page"
source: "https://linux.die.net/man/3/umad_free"
---

# umad_free(3) - Linux man page

## Name

umad_free - frees memory of umad buffers

## Synopsis

```
#include <infiniband/umad.h>
void umad_free(void *umad);
```

## Description

**umad_free()** frees memory previously allocated with **umad_alloc().**

## Return Value

**umad_free()** returns no value.

## See Also

***[umad_alloc](https://linux.die.net/man/3/umad_alloc)** (3)*

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>