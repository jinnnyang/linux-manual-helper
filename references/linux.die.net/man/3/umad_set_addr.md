---
title: umad_set_addr(3) - Linux man page
source: "https://linux.die.net/man/3/umad_set_addr"
---

# umad_set_addr(3) - Linux man page

## Name

umad_set_addr - set MAD address fields within umad buffer using host ordering

## Synopsis

```
#include <infiniband/umad.h>
int umad_set_addr(void *umad, int dlid, int dqp, int sl, int qkey);
```

## Description

**umad_set_addr()** sets the MAD address fields within the specified *umad* buffer using the provided host ordered fields. *dlid* is the destination LID. *dqp* is the destination QP (queue pair). *sl* is the SL (service level). *qkey* is the Q_Key (queue key).

## Return Value

**umad_set_addr()** returns 0 on success, and a negative value on errors. Currently, there are no errors indicated.

## See Also

***[umad_set_addr_net](https://linux.die.net/man/3/umad_set_addr_net)** (3)*

## Author

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>