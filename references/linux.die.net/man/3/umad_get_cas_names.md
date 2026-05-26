---
title: umad_get_cas_names(3) - Linux man page
source: "https://linux.die.net/man/3/umad_get_cas_names"
---

# umad_get_cas_names(3) - Linux man page

## Name

umad_get_cas_names - get list of available InfiniBand device names

## Synopsis

```
#include <infiniband/umad.h>
int umad_get_cas_names(char cas[][UMAD_CA_NAME_LEN], int max);
```

## Description

**umad_get_cas_names()** fills the *cas* array with up to *max* local IB devices (CAs) names. The argument *cas* is a character array with *max* entries, each with **UMAD_CA_NAME_LEN** characters.

## Return Value

**umad_get_cas_names()** returns a non-negative value equal to the number of entries filled, or -1 on errors.

## See Also

***[umad_get_ca_portguids](https://linux.die.net/man/3/umad_get_ca_portguids)** (3)* , ***[umad_open_port](https://linux.die.net/man/3/umad_open_port)** (3)*

## Authors

Hal Rosenstock <[halr@voltaire.com](mailto:halr@voltaire.com)>
Dotan Barak <[dotanb@mellanox.co.il](mailto:dotanb@mellanox.co.il)>