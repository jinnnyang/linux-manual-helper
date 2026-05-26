---
title: umad_close_port(3) - Linux man page
source: "https://linux.die.net/man/3/umad_close_port"
---

# umad_close_port(3) - Linux man page

## Name

umad_close_port - close InfiniBand device port for umad access

## Synopsis

```
#include <infiniband/umad.h>
int umad_close_port(int portid);
```

## Description

**umad_close_port()** closes the port specified by the handle *portid.*

## Return Value

**umad_close_port()** returns 0 on success, and a negative value on error. -EINVAL is returned if the *portid* is not a handle to a valid (open) port.

## See Also

***[umad_open_port](https://linux.die.net/man/3/umad_open_port)** (3)*

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>