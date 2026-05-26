---
title: "umad_alloc(3): allocate memory for umad buffers - Linux man page"
source: "https://linux.die.net/man/3/umad_alloc"
---

# umad_alloc(3) - Linux man page

## Name

umad_alloc - allocate memory for umad buffers

## Synopsis

```
#include <infiniband/umad.h>
void * umad_alloc(int num, size_t size);
```

## Description

**umad_alloc()** allocates memory for an array of *num* umad buffers of *size* bytes. Note that *size* should include the **umad_size()** plus the length (MAD_BLOCK_SIZE for normal MADs or the length returned from **umad_recv()** for RMPP MADs).

## Return Value

**umad_alloc()** returns NULL if out of memory.

## See Also

***[umad_free](https://linux.die.net/man/3/umad_free)** (3)*

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>