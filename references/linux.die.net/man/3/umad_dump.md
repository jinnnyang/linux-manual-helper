---
title: "umad_dump(3): dump umad buffer to stderr - Linux man page"
source: "https://linux.die.net/man/3/umad_dump"
---

# umad_dump(3) - Linux man page

## Name

umad_dump - dump umad buffer to stderr

## Synopsis

```
#include <infiniband/umad.h>
void umad_dump(void *umad);
```

## Description

**umad_dump()** dumps the given *umad* buffer to stderr.

## Return Value

**umad_dump()** returns no value.

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>