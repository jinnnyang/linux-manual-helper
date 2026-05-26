---
title: "umad_get_mad(3): MAD pointer of umad buffer - Linux man page"
source: "https://linux.die.net/man/3/umad_get_mad"
---

# umad_get_mad(3) - Linux man page

## Name

umad_get_mad - get the MAD pointer of a umad buffer

## Synopsis

```
#include <infiniband/umad.h>
void * umad_get_mad(void *umad);
```

## Description

**umad_get_mad()** returns a pointer to the MAD contained within the *umad* buffer.

## Return Value

**umad_get_mad()** returns a pointer to the MAD contained within the supplied *umad* buffer.

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>